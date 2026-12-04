"""
Tests for voice questions (speech-to-text). They use a fake Whisper model, so they need
neither faster-whisper nor a model download.

    python -m pytest tests/test_speech.py -v
"""

from types import SimpleNamespace

import pytest

from src.speech.transcriber import COURSE_VOCABULARY, SpeechTranscriber, TranscriptionError


class FakeWhisper:
    def __init__(self, segments, language="en", duration=3.2):
        self.segments = segments
        self.language = language
        self.duration = duration
        self.calls = []

    def transcribe(self, audio, **kw):
        import os
        assert isinstance(audio, str) and os.path.exists(audio)   # a real temporary file
        self.calls.append(dict(kw, path=audio))
        info = SimpleNamespace(language=self.language, language_probability=0.98, duration=self.duration)
        return iter(self.segments), info


def seg(text, avg_logprob=-0.2, no_speech_prob=0.01):
    return SimpleNamespace(text=text, avg_logprob=avg_logprob, no_speech_prob=no_speech_prob)


def test_transcribes_and_uses_course_vocabulary():
    fake = FakeWhisper([seg(" What is Laplace"), seg(" smoothing?  ")])
    t = SpeechTranscriber(model=fake, language="")
    out = t.transcribe(b"\x00" * 5000, content_type="audio/webm;codecs=opus")
    assert out["text"] == "What is Laplace smoothing?"
    assert out["language"] == "en" and out["duration"] == 3.2
    assert 0 < out["confidence"] <= 1
    kw = fake.calls[0]
    assert kw["initial_prompt"] == COURSE_VOCABULARY       # course terms bias the spelling
    assert kw["vad_filter"] is True and kw["language"] is None   # silence trimmed, language auto
    assert kw["path"].endswith(".webm")
    import os
    assert not os.path.exists(kw["path"])                     # temporary file cleaned up


def test_language_can_be_forced():
    fake = FakeWhisper([seg(" Qu'est-ce que la perplexité ?")], language="fr")
    out = SpeechTranscriber(model=fake).transcribe(b"\x00" * 5000, language="fr")
    assert fake.calls[0]["language"] == "fr" and out["language"] == "fr"
    assert SpeechTranscriber(model=FakeWhisper([seg("x y")])).transcribe(b"\x00", language="auto")


def test_silence_and_prompt_echo_are_rejected():
    silent = FakeWhisper([seg(" Thank you.", avg_logprob=-1.5, no_speech_prob=0.9)])
    with pytest.raises(TranscriptionError) as e:
        SpeechTranscriber(model=silent).transcribe(b"\x00" * 5000)
    assert e.value.status == 422
    echo = FakeWhisper([seg(" perplexity, Laplace smoothing, add-one smoothing,")])
    with pytest.raises(TranscriptionError):
        SpeechTranscriber(model=echo).transcribe(b"\x00" * 5000)
    short = FakeWhisper([seg(" Perplexity?")])            # a one-word question is still a question
    assert SpeechTranscriber(model=short).transcribe(b"\x00" * 5000)["text"] == "Perplexity?"


def test_empty_and_oversized_audio():
    t = SpeechTranscriber(model=FakeWhisper([seg("hi")]))
    with pytest.raises(TranscriptionError) as e:
        t.transcribe(b"")
    assert e.value.status == 400
    with pytest.raises(TranscriptionError) as e:
        t.transcribe(b"\x00" * (16 * 1024 * 1024))
    assert e.value.status == 413


def test_undecodable_audio_gives_a_clear_error():
    class Broken:
        def transcribe(self, audio, **kw):
            raise ValueError("invalid data found when processing input")
    with pytest.raises(TranscriptionError) as e:
        SpeechTranscriber(model=Broken()).transcribe(b"not audio")
    assert e.value.status == 422
    assert "invalid data" in str(e.value)                     # the real reason is shown


def test_falls_back_to_own_decoder_on_pyav_mismatch(monkeypatch):
    """faster-whisper < 1.1.1 + PyAV >= 14 → TypeError 'metadata_errors': decode ourselves."""
    import numpy as np
    from src.speech import transcriber as tr

    class OldFasterWhisper:
        def __init__(self):
            self.inputs = []

        def transcribe(self, audio, **kw):
            self.inputs.append(type(audio).__name__)
            if isinstance(audio, str):
                raise TypeError("open() got an unexpected keyword argument 'metadata_errors'")
            info = SimpleNamespace(language="en", language_probability=0.9, duration=len(audio) / 16000)
            return iter([seg(" What is perplexity?")]), info

    monkeypatch.setattr(tr, "decode_audio_file", lambda path: np.zeros(32000, dtype=np.float32))
    fake = OldFasterWhisper()
    out = SpeechTranscriber(model=fake).transcribe(b"\x00" * 5000, content_type="audio/webm")
    assert out["text"] == "What is perplexity?" and out["duration"] == 2.0
    assert fake.inputs == ["str", "ndarray"]


def test_status_reports_model():
    st = SpeechTranscriber(model=FakeWhisper([]), model_size="base").status()
    assert st["available"] and st["loaded"] and st["model"] == "base" and st["max_seconds"] == 60


def test_transcribe_endpoint_returns_text(monkeypatch):
    """The API endpoint takes the raw recording and returns the text (fake model)."""
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from backend.app.api import tutor

    fake = SpeechTranscriber(model=FakeWhisper([seg(" How does BPE build its vocabulary?")]))
    monkeypatch.setattr(tutor, "transcriber", fake)
    app = FastAPI()
    app.include_router(tutor.router, prefix="/api")
    client = TestClient(app)

    res = client.post("/api/tutor/transcribe", content=b"\x1a\x45\xdf\xa3" + b"\x00" * 4000,
                      headers={"Content-Type": "audio/webm"})
    assert res.status_code == 200, res.text
    assert res.json()["text"] == "How does BPE build its vocabulary?"

    res = client.post("/api/tutor/transcribe", content=b"", headers={"Content-Type": "audio/webm"})
    assert res.status_code == 400

    assert client.get("/api/tutor/voice/status").json()["loaded"] is True
