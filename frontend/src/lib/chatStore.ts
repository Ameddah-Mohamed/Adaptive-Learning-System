import { useSyncExternalStore } from 'react';
import type { ChatMessage } from './types';

let messages: ChatMessage[] = [];
const listeners = new Set<() => void>();

function emit() {
  listeners.forEach((listener) => listener());
}

export const chatStore = {
  subscribe(listener: () => void) {
    listeners.add(listener);
    return () => listeners.delete(listener);
  },
  getSnapshot() {
    return messages;
  },
  add(message: ChatMessage) {
    messages = [...messages, message].slice(-40);
    emit();
  },
  update(id: string, patch: Partial<ChatMessage>) {
    messages = messages.map((message) => (message.id === id ? { ...message, ...patch } : message));
    emit();
  },
  remove(id: string) {
    messages = messages.filter((message) => message.id !== id);
    emit();
  },
  clear() {
    messages = [];
    emit();
  },
};

export function useChat(): ChatMessage[] {
  return useSyncExternalStore(chatStore.subscribe, chatStore.getSnapshot, () => messages);
}
