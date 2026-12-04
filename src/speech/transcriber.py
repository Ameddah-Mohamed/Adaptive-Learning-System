"""
Speech-to-text for tutor questions: local and offline once the Whisper model is downloaded.

Flow:  browser mic (MediaRecorder: webm/opus, or mp4 on Safari)
       → POST /api/tutor/transcribe (raw audio body)
       → SpeechTranscriber.transcribe()  (faster-whisper, CTranslate2)
       → text shown in the chat box, checked by the student
       → sent like a typed question: RAG retrieval → similarity gate → guided mode → tutor LLM

faster-whisper decodes the audio with its bundled FFmpeg libraries (PyAV), so no system
ffmpeg is needed. The course vocabulary is passed to Whisper as an initial prompt so that terms
such as "perplexity", "Kneser-Ney", "BPE", "word2vec" or "CKY" are spelled the way the slides
spell them, which is what the retriever (BM25 in particular) needs.

Quick test from the terminal:
    python -m src.speech.transcriber --download          # fetch the model once (~460 MB for "small")
    python -m src.speech.transcriber question.wav        # transcribe a file

On Windows with Anaconda, KMP_DUPLICATE_LIB_OK=TRUE is set before Whisper loads, to avoid the
"OMP: Error #15 ... libiomp5md.dll already initialized" crash (two copies of Intel OpenMP).

Environment:
    WHISPER_MODEL     tiny | base | small | medium | large-v3 | distil-large-v3   (default: small)
    WHISPER_DEVICE    cpu | cuda | auto                                          (default: cpu)
    WHISPER_COMPUTE   int8 | int8_float16 | float16 | float32                    (default: int8)
    WHISPER_LANGUAGE  e.g. en or fr; empty = auto-detect                         (default: auto)
"""

from __future__ import annotations

import importlib.util
import logging
import math
import os
import re
import sys
import tempfile
import threading
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

MAX_AUDIO_BYTES = 15 * 1024 * 1024          # ~15 MB: far more than 60 s of opus audio
MAX_SECONDS = 60                             # the browser stops recording after this

# Course vocabulary used as Whisper's initial prompt (Whisper reads at most ~224 prompt tokens).
COURSE_VOCABULARY = (
    "A student asks a question about the NLP course: regular expressions, tokenization, "
    "byte-pair encoding (BPE), minimum edit distance, n-gram language models, Markov assumption, "
    "perplexity, Laplace smoothing, add-one smoothing, Kneser-Ney, interpolation, backoff, "
    "naive Bayes, logistic regression, sigmoid, softmax, cross-entropy, stochastic gradient descent, "
    "tf-idf, cosine similarity, word2vec, skip-gram, CBOW, negative sampling, GloVe, embeddings, "
    "backpropagation, RNN, LSTM, GRU, encoder-decoder, attention, self-attention, query, key, value, "
    "multi-head attention, positional embeddings, transformer, layer norm, BERT, masked language "
    "modeling, fine-tuning, LoRA, RLHF, top-k sampling, nucleus sampling, BM25, RAG, "
    "context-free grammar, CKY algorithm, Chomsky normal form, dependency parsing, arc-standard."
)

# Browser recording formats → file extension (the decoder is more reliable on real files)
AUDIO_SUFFIXES = {
    "audio/webm": ".webm", "video/webm": ".webm", "audio/ogg": ".ogg", "audio/mp4": ".mp4",
    "audio/mpeg": ".mp3", "audio/wav": ".wav", "audio/x-wav": ".wav", "audio/wave": ".wav",
}

# Whisper's usual "this segment is not speech" heuristic
NO_SPEECH_PROB = 0.6
LOW_LOGPROB = -1.0


class TranscriptionError(Exception):
    """An error whose message can be shown to the student, with the HTTP status to use."""

    def __init__(self, message: str, status: int = 400):
        super().__init__(message)
        self.status = status


def clean_transcript(text: str) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text.strip("\"'“”").strip()


def decode_audio_file(path: str, sampling_rate: int = 16000):
    """Decode a recording to 16 kHz mono float32 with PyAV.

    Used when the installed faster-whisper is older than PyAV: faster-whisper < 1.1.1 calls
    av.open(..., metadata_errors="ignore"), an argument that PyAV 14 removed (TypeError).
    """
    import av
    import numpy as np

    resampler = av.audio.resampler.AudioResampler(format="s16", layout="mono", rate=sampling_rate)
    parts = []

    def add(frames):
        if frames is None:
            return
        if not isinstance(frames, (list, tuple)):      # PyAV < 9 returns a single frame
            frames = [frames]
        for fr in frames:
            parts.append(fr.to_ndarray().reshape(-1))

    with av.open(path, mode="r") as container:
        if not container.streams.audio:
            raise ValueError("the recording has no audio track")
        for frame in container.decode(audio=0):
            frame.pts = None
            add(resampler.resample(frame))
        try:
            add(resampler.resample(None))                # flush the resampler
        except Exception:
            pass
    if not parts:
        raise ValueError("the recording contains no audio samples")
    return np.concatenate(parts).astype(np.float32) / 32768.0


def _looks_like_prompt_echo(text: str) -> bool:
    """On near-silence Whisper can repeat its prompt. Treat that as 'no speech'."""
    t = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", text.lower())).strip()
    if len(t.split()) < 4:              # "perplexity?" alone is a real (short) question
        return False
    vocab = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", COURSE_VOCABULARY.lower()))
    return t in vocab


class SpeechTranscriber:
    def __init__(
        self,
        model_size: Optional[str] = None,
        device: Optional[str] = None,
        compute_type: Optional[str] = None,
        language: Optional[str] = None,
        model: Any = None,                   # inject a ready model (tests)
    ):
        self.model_size = model_size or os.environ.get("WHISPER_MODEL", "small")
        self.device = device or os.environ.get("WHISPER_DEVICE", "cpu")
        self.compute_type = compute_type or os.environ.get("WHISPER_COMPUTE", "int8")
        lang = language if language is not None else os.environ.get("WHISPER_LANGUAGE", "")
        self.language = (lang or "").strip().lower() or None
        self._model = model
        self._lock = threading.Lock()
        self._load_error: Optional[str] = None

    # ------------------------------------------------------------ status/load
    @property
    def available(self) -> bool:
        return self._model is not None or importlib.util.find_spec("faster_whisper") is not None

    def status(self) -> Dict[str, Any]:
        detail = self._load_error
        if not self.available:
            detail = "Voice input needs the faster-whisper package on the server: pip install faster-whisper"
        return {
            "available": self.available and self._load_error is None,
            "loaded": self._model is not None,
            "model": self.model_size,
            "device": self.device,
            "language": self.language,
            "max_seconds": MAX_SECONDS,
            "detail": detail,
        }

    def load(self):
        if self._model is not None:
            return self._model
        with self._lock:
            if self._model is not None:
                return self._model
            if sys.platform == "win32":
                # Anaconda's numpy/torch (MKL) and CTranslate2 each ship Intel's OpenMP runtime
                # (libiomp5md.dll). Loading both aborts the whole process with "OMP: Error #15".
                # This is the standard workaround for that clash; it must be set before the import.
                os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
            try:
                from faster_whisper import WhisperModel
            except ImportError:
                raise TranscriptionError(
                    "Voice input isn't set up on the server yet (pip install faster-whisper).", 503)
            try:
                logger.info("Loading Whisper model %s on %s (%s)…", self.model_size, self.device, self.compute_type)
                self._model = WhisperModel(self.model_size, device=self.device, compute_type=self.compute_type)
                self._load_error = None
            except Exception as e:           # bad model name, no internet on first download, CUDA missing…
                self._load_error = f"Could not load the Whisper model '{self.model_size}': {e}"
                raise TranscriptionError(self._load_error, 503)
            return self._model

    # ------------------------------------------------------------- transcribe
    @staticmethod
    def _run(model, audio_input, lang):
        segments, info = model.transcribe(
            audio_input,                         # file path, or 16 kHz float32 samples
            language=lang,
            task="transcribe",
            beam_size=5,
            temperature=0.0,
            vad_filter=True,                     # drop silence before decoding
            condition_on_previous_text=False,
            initial_prompt=COURSE_VOCABULARY,
        )
        return list(segments), info              # decoding is lazy: run it here

    def transcribe(self, audio: bytes, language: Optional[str] = None,
                   content_type: Optional[str] = None) -> Dict[str, Any]:
        if not audio:
            raise TranscriptionError("No audio was received.")
        if len(audio) > MAX_AUDIO_BYTES:
            raise TranscriptionError(f"The recording is too long (max {MAX_SECONDS} seconds).", 413)
        model = self.load()
        lang = (language or self.language or "").strip().lower()
        lang = None if lang in ("", "auto") else lang
        mime = (content_type or "").split(";")[0].strip().lower()
        suffix = AUDIO_SUFFIXES.get(mime, ".webm")
        # Write the recording to a temporary file: PyAV (used by faster-whisper) decodes browser
        # recordings (webm/opus without duration metadata) more reliably from a real file.
        fd, path = tempfile.mkstemp(prefix="tutor_voice_", suffix=suffix)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(audio)
            try:
                segments, info = self._run(model, path, lang)
            except TypeError as e:
                if "metadata_errors" not in str(e):
                    raise
                # faster-whisper older than the installed PyAV: decode the audio ourselves
                logger.info("faster-whisper/PyAV version mismatch: decoding the recording with PyAV directly")
                segments, info = self._run(model, decode_audio_file(path), lang)
        except TranscriptionError:
            raise
        except Exception as e:
            logger.exception("Whisper could not transcribe the recording (%s, %d bytes)", mime or "?", len(audio))
            raise TranscriptionError(
                f"The recording could not be transcribed ({type(e).__name__}: {str(e)[:200]}).", 422)
        finally:
            try:
                os.remove(path)
            except OSError:
                pass

        speech = [s for s in segments
                  if not (getattr(s, "no_speech_prob", 0.0) > NO_SPEECH_PROB
                          and getattr(s, "avg_logprob", 0.0) < LOW_LOGPROB)]
        text = clean_transcript(" ".join(getattr(s, "text", "") for s in speech))
        if not text or _looks_like_prompt_echo(text):
            raise TranscriptionError(
                "I couldn't hear a question in that recording. Try again a little closer to the microphone.", 422)
        logprobs = [getattr(s, "avg_logprob", None) for s in speech]
        logprobs = [lp for lp in logprobs if lp is not None]
        confidence = round(math.exp(sum(logprobs) / len(logprobs)), 3) if logprobs else None
        return {
            "text": text,
            "language": getattr(info, "language", None),
            "language_probability": round(float(getattr(info, "language_probability", 0.0) or 0.0), 3),
            "duration": round(float(getattr(info, "duration", 0.0) or 0.0), 2),
            "confidence": confidence,
            "model": self.model_size,
        }


def _cli(argv: List[str]) -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    t = SpeechTranscriber()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    if argv[0] == "--download":
        t.load()
        print(f"Whisper model '{t.model_size}' is ready ({t.device}, {t.compute_type}).")
        return
    ext = os.path.splitext(argv[0])[1].lower()
    mime = next((m for m, e in AUDIO_SUFFIXES.items() if e == ext), None)
    with open(argv[0], "rb") as f:
        out = t.transcribe(f.read(), language=argv[1] if len(argv) > 1 else None, content_type=mime)
    print(out["text"])
    print(f"(language {out['language']} p={out['language_probability']}, {out['duration']} s, "
          f"confidence {out['confidence']}, model {out['model']})")


if __name__ == "__main__":
    try:
        _cli(sys.argv[1:])
    except TranscriptionError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
