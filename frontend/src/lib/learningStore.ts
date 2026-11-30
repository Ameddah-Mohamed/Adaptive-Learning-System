import { useSyncExternalStore } from 'react';
import type {
  BookmarkType,
  CodeAttempt,
  GradeAttempt,
  LearningBookmark,
  LearningEvent,
  LearningSnapshot,
  QuizAttempt,
} from './types';
import { uid } from './utils';

const STORAGE_KEY = 'ensia-nlp-learning-v1';
const MAX_EVENTS = 120;

const EMPTY: LearningSnapshot = {
  events: [],
  quizAttempts: [],
  codeAttempts: [],
  gradeAttempts: [],
  bookmarks: [],
  exploredChapters: [],
  lastChapter: null,
  lastVisit: null,
};

function read(): LearningSnapshot {
  if (typeof window === 'undefined') return EMPTY;
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return EMPTY;
    const parsed = JSON.parse(raw) as Partial<LearningSnapshot>;
    return {
      events: Array.isArray(parsed.events) ? parsed.events : [],
      quizAttempts: Array.isArray(parsed.quizAttempts) ? parsed.quizAttempts : [],
      codeAttempts: Array.isArray(parsed.codeAttempts) ? parsed.codeAttempts : [],
      gradeAttempts: Array.isArray(parsed.gradeAttempts) ? parsed.gradeAttempts : [],
      bookmarks: Array.isArray(parsed.bookmarks) ? parsed.bookmarks : [],
      exploredChapters: Array.isArray(parsed.exploredChapters) ? parsed.exploredChapters : [],
      lastChapter: typeof parsed.lastChapter === 'number' ? parsed.lastChapter : null,
      lastVisit: typeof parsed.lastVisit === 'number' ? parsed.lastVisit : null,
    };
  } catch {
    return EMPTY;
  }
}

let state: LearningSnapshot = read();
const listeners = new Set<() => void>();

function emit() {
  listeners.forEach((listener) => listener());
}

function commit(next: LearningSnapshot) {
  state = next;
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  } catch {
    /* keep the in-memory state when storage is full or blocked */
  }
  emit();
}

function withEvent(next: LearningSnapshot, event: Omit<LearningEvent, 'id' | 'timestamp'>): LearningSnapshot {
  const entry: LearningEvent = {
    ...event,
    id: uid('evt'),
    timestamp: Date.now(),
  };
  return { ...next, events: [entry, ...next.events].slice(0, MAX_EVENTS) };
}

export const learningStore = {
  subscribe(listener: () => void) {
    listeners.add(listener);
    return () => listeners.delete(listener);
  },
  getSnapshot() {
    return state;
  },
  recordEvent(event: Omit<LearningEvent, 'id' | 'timestamp'>) {
    commit(withEvent(state, event));
  },
  recordQuizAttempt(attempt: Omit<QuizAttempt, 'id' | 'timestamp'>) {
    const entry: QuizAttempt = { ...attempt, id: uid('quiz'), timestamp: Date.now() };
    const base = { ...state, quizAttempts: [entry, ...state.quizAttempts].slice(0, 500) };
    commit(
      withEvent(base, {
        kind: 'quiz',
        title: attempt.correct ? 'Correct answer' : 'Practice attempt',
        detail: attempt.topic,
        chapter: null,
      }),
    );
  },
  recordCodeAttempt(attempt: Omit<CodeAttempt, 'id' | 'timestamp'>) {
    const entry: CodeAttempt = { ...attempt, id: uid('code'), timestamp: Date.now() };
    const base = { ...state, codeAttempts: [entry, ...state.codeAttempts].slice(0, 200) };
    commit(
      withEvent(base, {
        kind: 'code',
        title: attempt.success ? 'All tests passed' : 'Test run failed',
        detail: `${attempt.taskTitle} · ${attempt.passed}/${attempt.total} tests`,
      }),
    );
  },
  recordGradeAttempt(attempt: Omit<GradeAttempt, 'id' | 'timestamp'>) {
    const entry: GradeAttempt = { ...attempt, id: uid('grade'), timestamp: Date.now() };
    const base = { ...state, gradeAttempts: [entry, ...state.gradeAttempts].slice(0, 200) };
    commit(
      withEvent(base, {
        kind: 'grade',
        title: 'Submission evaluated',
        detail: `${attempt.title} · ${attempt.earned}/${attempt.total}`,
      }),
    );
  },
  visitChapter(chapter: number | null) {
    const explored = chapter == null || state.exploredChapters.includes(chapter)
      ? state.exploredChapters
      : [...state.exploredChapters, chapter];
    commit({
      ...state,
      exploredChapters: explored,
      lastChapter: chapter ?? state.lastChapter,
      lastVisit: Date.now(),
    });
  },
  toggleBookmark(bookmark: { id: string; type: BookmarkType; title: string; subtitle?: string; chapter?: number | null; content?: string; citation?: string }): boolean {
    const exists = state.bookmarks.some((item) => item.id === bookmark.id);
    if (exists) {
      commit({ ...state, bookmarks: state.bookmarks.filter((item) => item.id !== bookmark.id) });
      return false;
    }
    const entry: LearningBookmark = { ...bookmark, timestamp: Date.now() };
    commit({ ...state, bookmarks: [entry, ...state.bookmarks] });
    return true;
  },
  removeBookmark(id: string) {
    commit({ ...state, bookmarks: state.bookmarks.filter((item) => item.id !== id) });
  },
  clear() {
    commit({ ...EMPTY });
  },
};

export function useLearning(): LearningSnapshot {
  return useSyncExternalStore(learningStore.subscribe, learningStore.getSnapshot, () => EMPTY);
}

export function useIsBookmarked(id: string): boolean {
  const data = useLearning();
  return data.bookmarks.some((item) => item.id === id);
}
