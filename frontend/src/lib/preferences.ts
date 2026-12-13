import { useSyncExternalStore } from 'react';

export type Density = 'comfortable' | 'compact';

export interface Preferences {
  studentId: string;
  model: string;
  retrievalDepth: number;
  defaultChapter: number | null;
  reduceMotion: boolean;
  density: Density;
  streaming: boolean;
}

export const MODEL_OPTIONS = [
  { id: 'qwen3.5:latest', label: 'Qwen 3.5', note: 'General tutor · grounded reasoning' },
  { id: 'qwen2.5-coder:7b', label: 'Qwen 2.5 Coder 7B', note: 'Code diagnosis · grading' },
  { id: 'gemma3:latest', label: 'Gemma 3', note: 'Alternative general model' },
];

export const DEFAULT_STUDENT_ID = 'default_student';

const DEFAULT_PREFERENCES: Preferences = {
  studentId: DEFAULT_STUDENT_ID,
  model: 'qwen3.5:latest',
  retrievalDepth: 3,
  defaultChapter: null,
  reduceMotion: false,
  density: 'comfortable',
  streaming: true,
};

export function normalizeStudentId(value: string | null | undefined): string {
  const cleaned = (value || '').trim();
  return cleaned || DEFAULT_STUDENT_ID;
}

const STORAGE_KEY = 'ensia-nlp-preferences-v1';

function read(): Preferences {
  if (typeof window === 'undefined') return DEFAULT_PREFERENCES;
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return DEFAULT_PREFERENCES;
    const parsed = JSON.parse(raw);
    return { ...DEFAULT_PREFERENCES, ...parsed };
  } catch {
    return DEFAULT_PREFERENCES;
  }
}

let state: Preferences = read();
const listeners = new Set<() => void>();

function emit() {
  listeners.forEach((listener) => listener());
}

function persist() {
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch {
    /* storage may be unavailable; keep in-memory preferences */
  }
}

export const preferencesStore = {
  subscribe(listener: () => void) {
    listeners.add(listener);
    return () => listeners.delete(listener);
  },
  getSnapshot() {
    return state;
  },
  update(patch: Partial<Preferences>) {
    const next = { ...state, ...patch };
    if (patch.studentId !== undefined) {
      next.studentId = normalizeStudentId(patch.studentId);
    }
    state = next;
    persist();
    emit();
  },
  reset() {
    state = { ...DEFAULT_PREFERENCES };
    persist();
    emit();
  },
};

export function usePreferences(): Preferences {
  return useSyncExternalStore(preferencesStore.subscribe, preferencesStore.getSnapshot, () => DEFAULT_PREFERENCES);
}
