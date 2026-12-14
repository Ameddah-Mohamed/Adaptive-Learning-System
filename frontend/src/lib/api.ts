import { 
  CitationItem, 
  QuizResponse, 
  EvaluationResult, 
  CodingTask, 
  SandboxResponse, 
  KnowledgeChunk,
  KnowledgeStats
} from './types';

const API_BASE = import.meta.env.VITE_API_BASE || '/api';

export async function askTutor(
  question: string, 
  options: { model?: string; chapter_filter?: number | null; top_k?: number } = {}
): Promise<{ question: string; answer: string; citations: CitationItem[] }> {
  const res = await fetch(`${API_BASE}/tutor/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      question,
      model: options.model,
      chapter_filter: options.chapter_filter,
      top_k: options.top_k || 3
    })
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to query tutor');
  }
  return res.json();
}

export async function generateQuiz(
  topic: string, 
  difficulty: string, 
  questionType: string,
  model?: string
): Promise<QuizResponse> {
  const res = await fetch(`${API_BASE}/quiz/generate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      topic,
      difficulty,
      question_type: questionType,
      model
    })
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to generate quiz');
  }
  return res.json();
}

export async function gradeSubmission(
  problemStatement: string,
  markingScheme: string,
  studentSubmission: string,
  model?: string
): Promise<{ problem_statement: string; student_submission: string; evaluation: EvaluationResult }> {
  const res = await fetch(`${API_BASE}/evaluator/grade`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      problem_statement: problemStatement,
      marking_scheme: markingScheme,
      student_submission: studentSubmission,
      model
    })
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to evaluate submission');
  }
  return res.json();
}

export async function getCodingTasks(): Promise<CodingTask[]> {
  const res = await fetch(`${API_BASE}/sandbox/tasks`);
  if (!res.ok) throw new Error('Failed to load coding tasks');
  return res.json();
}

export async function runCodeSubmission(
  taskId: string, 
  code: string, 
  model?: string
): Promise<SandboxResponse> {
  const res = await fetch(`${API_BASE}/sandbox/run`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      task_id: taskId,
      code,
      request_ai_diagnosis: true,
      model
    })
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to execute code');
  }
  return res.json();
}

export async function searchKnowledge(
  query: string, 
  topK: number = 4, 
  chapterFilter?: number | null
): Promise<{ query: string; results_count: number; results: KnowledgeChunk[] }> {
  const res = await fetch(`${API_BASE}/knowledge/search`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      query,
      top_k: topK,
      chapter_filter: chapterFilter
    })
  });
  if (!res.ok) throw new Error('Search failed');
  return res.json();
}

export async function getKnowledgeStats(): Promise<KnowledgeStats> {
  const res = await fetch(`${API_BASE}/knowledge/stats`);
  if (!res.ok) throw new Error('Failed to fetch knowledge base stats');
  return res.json();
}

export interface StreamHandlers {
  onCitations?: (citations: CitationItem[]) => void;
  onToken?: (token: string, fullText: string) => void;
  onDone?: (fullText: string) => void;
  signal?: AbortSignal;
}

/**
 * Consumes the backend's SSE tutor stream (`/api/tutor/chat/stream`).
 * Falls back cleanly to an error if the browser cannot read a stream body.
 */
export async function streamTutor(
  question: string,
  options: { model?: string; chapter_filter?: number | null; top_k?: number } = {},
  handlers: StreamHandlers = {}
): Promise<{ answer: string; citations: CitationItem[] }> {
  const res = await fetch(`${API_BASE}/tutor/chat/stream`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      question,
      model: options.model,
      chapter_filter: options.chapter_filter,
      top_k: options.top_k || 3,
    }),
    signal: handlers.signal,
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to query tutor');
  }
  if (!res.body) throw new Error('Streaming is not supported by this browser.');

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = '';
  let answer = '';
  let citations: CitationItem[] = [];

  const handleBlock = (block: string) => {
    if (!block.trim()) return;
    const lines = block.split(/\r?\n/);
    let event = 'message';
    const dataLines: string[] = [];
    for (const line of lines) {
      if (line.startsWith('event:')) event = line.slice(6).trim();
      else if (line.startsWith('data:')) dataLines.push(line.slice(5).trimStart());
    }
    if (!dataLines.length) return;
    const raw = dataLines.join('\n');
    let payload: any = {};
    try {
      payload = JSON.parse(raw);
    } catch {
      return;
    }
    if (event === 'citations') {
      citations = Array.isArray(payload) ? payload : [];
      handlers.onCitations?.(citations);
    } else if (event === 'token') {
      const token = typeof payload.token === 'string' ? payload.token : '';
      if (token) {
        answer += token;
        handlers.onToken?.(token, answer);
      }
    } else if (event === 'done') {
      handlers.onDone?.(answer);
    }
  };

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    let boundary = buffer.indexOf('\n\n');
    while (boundary !== -1) {
      handleBlock(buffer.slice(0, boundary));
      buffer = buffer.slice(boundary + 2);
      boundary = buffer.indexOf('\n\n');
    }
  }
  buffer += decoder.decode();
  if (buffer.trim()) handleBlock(buffer);

  return { answer, citations };
}

// ---------------------------------------------------------------------------
// Voice questions (speech-to-text on the backend with faster-whisper)
// ---------------------------------------------------------------------------

export interface TranscriptionResult {
  text: string;
  language?: string | null;
  language_probability?: number | null;
  duration: number;
  confidence?: number | null;
  model: string;
}

export interface VoiceStatus {
  available: boolean;
  loaded: boolean;
  model: string;
  device?: string;
  language?: string | null;
  max_seconds: number;
  detail?: string | null;
}

export async function getVoiceStatus(): Promise<VoiceStatus> {
  const res = await fetch(`${API_BASE}/tutor/voice/status`);
  if (!res.ok) throw new Error('Voice status unavailable');
  return res.json();
}

/** Sends a recorded question (raw audio body) and returns the transcribed text. */
export async function transcribeAudio(
  audio: Blob,
  language?: string | null,
  signal?: AbortSignal
): Promise<TranscriptionResult> {
  const query = language ? `?language=${encodeURIComponent(language)}` : '';
  const res = await fetch(`${API_BASE}/tutor/transcribe${query}`, {
    method: 'POST',
    headers: { 'Content-Type': audio.type || 'application/octet-stream' },
    body: audio,
    signal,
  });
  if (!res.ok) {
    // An empty 500 comes from the Vite proxy when the backend on port 8000 is not running.
    const fallback = res.status >= 500 ? 'Internal Server Error' : 'Transcription failed';
    const err = await res.json().catch(() => ({ detail: fallback }));
    throw new Error(err.detail || fallback);
  }
  return res.json();
}
