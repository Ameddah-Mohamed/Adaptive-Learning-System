import React, { useEffect, useRef, useState } from 'react';
import { Loader2, Mic, MicOff, Square } from 'lucide-react';
import { getVoiceStatus, transcribeAudio } from '../lib/api';
import type { TranscriptionResult } from '../lib/api';
import { cn } from '../lib/utils';
import { Tooltip } from './ui/Tooltip';

/**
 * Microphone button for the tutor composer.
 *
 * Click to record, click again to stop (Esc cancels). The recording is sent to
 * POST /api/tutor/transcribe (faster-whisper on the backend) and the text is handed to
 * `onTranscript`, which puts it in the chat box so the student can check it before
 * sending it to the tutor like a typed question (same RAG + model path).
 */

const MAX_SECONDS = 60;
const MIN_BYTES = 1500; // shorter than this is a click, not a question
const TRANSCRIBE_TIMEOUT_MS = 120_000; // first use can include loading the Whisper model
const MIME_CANDIDATES = ['audio/webm;codecs=opus', 'audio/webm', 'audio/ogg;codecs=opus', 'audio/mp4'];

type Phase = 'idle' | 'recording' | 'transcribing';

interface VoiceInputButtonProps {
  disabled?: boolean;
  language?: string | null;
  onTranscript: (text: string, result: TranscriptionResult) => void;
  onError: (message: string) => void;
}

const formatSeconds = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

export const VoiceInputButton: React.FC<VoiceInputButtonProps> = ({ disabled, language, onTranscript, onError }) => {
  const [phase, setPhase] = useState<Phase>('idle');
  const [seconds, setSeconds] = useState(0);
  const [serverIssue, setServerIssue] = useState<string | null>(null);

  const recorderRef = useRef<MediaRecorder | null>(null);
  const streamRef = useRef<MediaStream | null>(null);
  const chunksRef = useRef<Blob[]>([]);
  const timerRef = useRef<number | null>(null);
  const abortRef = useRef<AbortController | null>(null);
  const cancelledRef = useRef(false);
  const unmountedRef = useRef(false);

  const browserSupported =
    typeof window !== 'undefined' &&
    typeof navigator !== 'undefined' &&
    !!navigator.mediaDevices?.getUserMedia &&
    typeof (window as any).MediaRecorder !== 'undefined';

  // Ask the backend once whether voice input is set up (faster-whisper installed).
  useEffect(() => {
    let active = true;
    getVoiceStatus()
      .then((status) => {
        if (active) setServerIssue(status.available ? null : status.detail || 'Voice input is not set up on the server.');
      })
      .catch(() => {
        /* backend unreachable: errors are reported when the student tries */
      });
    return () => {
      active = false;
    };
  }, []);

  const releaseMic = () => {
    if (timerRef.current) {
      window.clearInterval(timerRef.current);
      timerRef.current = null;
    }
    streamRef.current?.getTracks().forEach((track) => track.stop());
    streamRef.current = null;
    recorderRef.current = null;
  };

  useEffect(() => {
    // React StrictMode (dev) mounts, unmounts and re-mounts every component once: reset the
    // flag on (re-)mount, otherwise every recording is silently dropped as "unmounted".
    unmountedRef.current = false;
    return () => {
      unmountedRef.current = true;
      cancelledRef.current = true;
      if (recorderRef.current && recorderRef.current.state === 'recording') recorderRef.current.stop();
      abortRef.current?.abort();
      releaseMic();
    };
  }, []);

  const stop = () => {
    if (timerRef.current) {
      window.clearInterval(timerRef.current);
      timerRef.current = null;
    }
    const recorder = recorderRef.current;
    if (recorder && recorder.state === 'recording') {
      recorder.stop(); // → onstop → finish()
    } else {
      releaseMic();
      setPhase('idle');
    }
  };

  const cancel = () => {
    cancelledRef.current = true;
    stop();
  };

  // Esc cancels a recording in progress.
  useEffect(() => {
    if (phase !== 'recording') return;
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        event.preventDefault();
        cancel();
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [phase]);

  const finish = async (mimeType: string) => {
    const blob = new Blob(chunksRef.current, { type: mimeType.split(';')[0] || 'audio/webm' });
    chunksRef.current = [];
    releaseMic();
    if (cancelledRef.current || unmountedRef.current) {
      if (!unmountedRef.current) setPhase('idle');
      return;
    }
    if (blob.size < MIN_BYTES) {
      setPhase('idle');
      onError('The recording was too short. Click the mic, ask your question, then click again to stop.');
      return;
    }
    setPhase('transcribing');
    const controller = new AbortController();
    abortRef.current = controller;
    let timedOut = false;
    const timeout = window.setTimeout(() => {
      timedOut = true;
      controller.abort();
    }, TRANSCRIBE_TIMEOUT_MS);
    try {
      const result = await transcribeAudio(blob, language, controller.signal);
      if (!unmountedRef.current) onTranscript(result.text, result);
    } catch (err) {
      if (unmountedRef.current) return;
      if (timedOut) {
        onError('Transcription took too long. Check that the backend is running and that the Whisper model has finished downloading.');
      } else if (!controller.signal.aborted) {
        const message = err instanceof Error ? err.message : 'Transcription failed';
        onError(
          /internal server error|failed to fetch|networkerror/i.test(message)
            ? 'Could not reach the backend. Check that it is running on port 8000.'
            : message
        );
      }
    } finally {
      window.clearTimeout(timeout);
      abortRef.current = null;
      if (!unmountedRef.current) setPhase('idle');
    }
  };

  const start = async () => {
    if (!browserSupported) {
      onError('Voice input is not supported in this browser. Try Chrome, Edge or Firefox.');
      return;
    }
    if (serverIssue) {
      onError(serverIssue);
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        audio: { echoCancellation: true, noiseSuppression: true, channelCount: 1 },
      });
      streamRef.current = stream;
      const mimeType = MIME_CANDIDATES.find((type) => MediaRecorder.isTypeSupported(type));
      const recorder = new MediaRecorder(stream, mimeType ? { mimeType } : undefined);
      chunksRef.current = [];
      cancelledRef.current = false;
      recorder.ondataavailable = (event: BlobEvent) => {
        if (event.data && event.data.size > 0) chunksRef.current.push(event.data);
      };
      recorder.onstop = () => {
        void finish(recorder.mimeType || mimeType || 'audio/webm');
      };
      recorderRef.current = recorder;
      recorder.start();
      setSeconds(0);
      setPhase('recording');
      const startedAt = Date.now();
      timerRef.current = window.setInterval(() => {
        const elapsed = Math.floor((Date.now() - startedAt) / 1000);
        setSeconds(elapsed);
        if (elapsed >= MAX_SECONDS) stop();
      }, 250);
    } catch (err) {
      releaseMic();
      setPhase('idle');
      const name = (err as { name?: string })?.name;
      onError(
        name === 'NotAllowedError'
          ? 'Microphone access was blocked. Allow it from the icon in the address bar, then try again.'
          : name === 'NotFoundError'
            ? 'No microphone was found on this device.'
            : 'Could not start the microphone.'
      );
    }
  };

  const unavailable = !browserSupported || !!serverIssue;
  const tooltip =
    phase === 'recording'
      ? `Click to stop · Esc to cancel · max ${MAX_SECONDS} s`
      : phase === 'transcribing'
        ? 'Transcribing your question…'
        : unavailable
          ? serverIssue || 'Voice input is not supported in this browser'
          : 'Ask by voice: speak, then check the text before sending';

  return (
    <Tooltip label={tooltip} side="top">
      <button
        type="button"
        onClick={phase === 'recording' ? stop : start}
        disabled={disabled || phase === 'transcribing'}
        aria-label={phase === 'recording' ? `Stop recording (${formatSeconds(seconds)})` : 'Ask by voice'}
        aria-pressed={phase === 'recording'}
        className={cn(
          'focus-ring inline-flex h-8 items-center gap-1.5 rounded-lg border px-2.5 text-xs transition-colors disabled:cursor-not-allowed disabled:opacity-50',
          phase === 'recording'
            ? 'border-danger/30 bg-danger/10 text-danger hover:bg-danger/15'
            : unavailable
              ? 'border-line bg-transparent text-subtle'
              : 'border-line bg-transparent text-muted hover:border-line-strong hover:bg-white/[0.03] hover:text-ink'
        )}
      >
        {phase === 'transcribing' ? (
          <Loader2 className="h-3.5 w-3.5 animate-spin" />
        ) : phase === 'recording' ? (
          <Square className="h-3 w-3 animate-pulse fill-current" />
        ) : unavailable ? (
          <MicOff className="h-3.5 w-3.5" />
        ) : (
          <Mic className="h-3.5 w-3.5" />
        )}
        {phase === 'recording' && <span className="font-mono tabular-nums">{formatSeconds(seconds)}</span>}
        {phase === 'transcribing' && <span>Transcribing…</span>}
      </button>
    </Tooltip>
  );
};
