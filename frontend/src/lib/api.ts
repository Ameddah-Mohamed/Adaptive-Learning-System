import {
  BackendLearningEvent,
  CitationItem,
  QuizResponse,
  QuizSubmitResponse,
  LearnerProfile,
  PracticeRecommendation,
  EvaluationResult,
  CodingTask,
  SandboxResponse,
  KnowledgeChunk,
  KnowledgeStats,
  InstructorOverview,
  UploadQuestionPayload,
} from './types';
import { preferencesStore } from './preferences';

const API_BASE = import.meta.env.VITE_API_BASE || '/api';

function activeStudentId(override?: string): string {
  return (override || preferencesStore.getSnapshot().studentId || 'default_student').trim() || 'default_student';
}

export async function askTutor(
  question: string,
  options: { model?: string; chapter_filter?: number | null; top_k?: number; session_id?: string; student_id?: string } = {}
): Promise<{ question: string; answer: string; citations: CitationItem[]; session_id?: string; abstained?: boolean }> {
  const res = await fetch(`${API_BASE}/tutor/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      question,
      model: options.model,
      chapter_filter: options.chapter_filter,
      top_k: options.top_k || 3,
      session_id: options.session_id || 'default_session',
      student_id: activeStudentId(options.student_id),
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
  model?: string,
  options: { chapter?: number | null; student_id?: string; adaptive?: boolean } = {}
): Promise<QuizResponse> {
  const res = await fetch(`${API_BASE}/quiz/generate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      topic,
      difficulty,
      question_type: questionType,
      model,
      chapter: options.chapter ?? null,
      student_id: activeStudentId(options.student_id),
      adaptive: Boolean(options.adaptive),
    })
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to generate quiz');
  }
  return res.json();
}

export interface QuizSubmitPayload {
  chapter?: number | null;
  topic: string;
  difficulty: string;
  selected_answer: string;
  correct_answer: string;
  points?: number;
  awarded_points?: number;
  student_id?: string;
  question_text?: string;
}

export async function submitQuizAnswer(payload: QuizSubmitPayload): Promise<QuizSubmitResponse> {
  const res = await fetch(`${API_BASE}/quiz/submit`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      ...payload,
      student_id: activeStudentId(payload.student_id),
    }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to submit quiz answer');
  }
  return res.json();
}

export async function getQuizRecommendation(studentId?: string): Promise<PracticeRecommendation> {
  const sid = encodeURIComponent(activeStudentId(studentId));
  const res = await fetch(`${API_BASE}/quiz/recommendation?student_id=${sid}`);
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to fetch quiz recommendation');
  }
  return res.json();
}

export async function getLearnerProfile(studentId?: string): Promise<LearnerProfile> {
  const sid = encodeURIComponent(activeStudentId(studentId));
  const res = await fetch(`${API_BASE}/learner/profile?student_id=${sid}`);
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to fetch learner profile');
  }
  return res.json();
}

export async function getLearnerRecommendations(studentId?: string): Promise<PracticeRecommendation> {
  const sid = encodeURIComponent(activeStudentId(studentId));
  const res = await fetch(`${API_BASE}/learner/recommendations?student_id=${sid}`);
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to fetch learner recommendations');
  }
  return res.json();
}

export async function getLearnerEvents(studentId?: string, limit: number = 50): Promise<BackendLearningEvent[]> {
  const sid = encodeURIComponent(activeStudentId(studentId));
  const res = await fetch(`${API_BASE}/learner/events?student_id=${sid}&limit=${limit}`);
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to fetch learning events');
  }
  return res.json();
}

export async function resetLearnerState(studentId?: string): Promise<{ status: string; message: string }> {
  const res = await fetch(`${API_BASE}/learner/reset`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ student_id: activeStudentId(studentId) }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Network error' }));
    throw new Error(err.detail || 'Failed to reset learner progress');
  }
  return res.json();
}

export async function gradeSubmission(
  problemStatement: string,
  markingScheme: string,
  studentSubmission: string,
  model?: string,
  options: { student_id?: string; chapter?: number | null; topic?: string | null } = {}
): Promise<{ problem_statement: string; student_submission: string; evaluation: EvaluationResult }> {
  const res = await fetch(`${API_BASE}/evaluator/grade`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      problem_statement: problemStatement,
      marking_scheme: markingScheme,
      student_submission: studentSubmission,
      model,
      student_id: activeStudentId(options.student_id),
      chapter: options.chapter ?? null,
      topic: options.topic ?? null,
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
  model?: string,
  options: { request_ai_diagnosis?: boolean; student_id?: string } = {}
): Promise<SandboxResponse> {
  const res = await fetch(`${API_BASE}/sandbox/run`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      task_id: taskId,
      code,
      request_ai_diagnosis: options.request_ai_diagnosis ?? true,
      model,
      student_id: activeStudentId(options.student_id),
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
  options: { model?: string; chapter_filter?: number | null; top_k?: number; session_id?: string; student_id?: string } = {},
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
      session_id: options.session_id || 'default_session',
      student_id: activeStudentId(options.student_id),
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

// ---------------------------------------------------------------------------
// Instructor Dashboard & Quiz Upload
// ---------------------------------------------------------------------------

export async function instructorLogin(
  accessCode: string,
  instructorName?: string,
): Promise<{ authenticated: boolean; token: string; instructor_name: string }> {
  const res = await fetch(`${API_BASE}/instructor/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      access_code: accessCode,
      instructor_name: instructorName || undefined,
    }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Invalid instructor access code' }));
    throw new Error(err.detail || 'Instructor login failed');
  }
  return res.json();
}

export async function verifyInstructorToken(
  token: string,
): Promise<{ authenticated: boolean; instructor_name: string }> {
  const res = await fetch(`${API_BASE}/instructor/verify`, {
    headers: { 'X-Instructor-Token': token },
  });
  if (!res.ok) throw new Error('Instructor session invalid');
  return res.json();
}

export async function getInstructorOverview(token: string): Promise<InstructorOverview> {
  const res = await fetch(`${API_BASE}/instructor/overview`, {
    headers: { 'X-Instructor-Token': token },
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Failed to load instructor overview' }));
    throw new Error(err.detail || 'Failed to load instructor overview');
  }
  return res.json();
}

export async function listInstructorQuestions(
  token: string,
): Promise<{ questions: Array<Record<string, any>>; exercise_bank_total: number; rubrics_total: number }> {
  const res = await fetch(`${API_BASE}/instructor/questions`, {
    headers: { 'X-Instructor-Token': token },
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Failed to fetch uploaded questions' }));
    throw new Error(err.detail || 'Failed to fetch uploaded questions');
  }
  return res.json();
}

export async function uploadInstructorQuestion(
  token: string,
  payload: UploadQuestionPayload,
): Promise<{ status: string; id: string; chapter: number | null; target_file: string; question: Record<string, any> }> {
  const res = await fetch(`${API_BASE}/instructor/questions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-Instructor-Token': token,
    },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Question upload failed' }));
    throw new Error(err.detail || 'Question upload failed');
  }
  return res.json();
}
