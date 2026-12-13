import { useCallback, useEffect, useState } from 'react';
import type { Route } from './types';

const ROUTES: Route[] = [
  'tutor',
  'library',
  'quiz',
  'sandbox',
  'grader',
  'analytics',
  'knowledge',
  'bookmarks',
  'settings',
  'instructor',
];

export const ROUTE_META: Record<Route, { label: string; group: string }> = {
  tutor: { label: 'AI Tutor', group: 'Learning' },
  library: { label: 'Course Library', group: 'Learning' },
  quiz: { label: 'Practice Lab', group: 'Learning' },
  sandbox: { label: 'Coding Lab', group: 'Learning' },
  grader: { label: 'Grading', group: 'Evaluation' },
  analytics: { label: 'Progress', group: 'Evaluation' },
  knowledge: { label: 'Knowledge Base', group: 'Reference' },
  bookmarks: { label: 'Bookmarks', group: 'Workspace' },
  settings: { label: 'Settings', group: 'Workspace' },
  instructor: { label: 'Instructor', group: 'Workspace' },
};

function parseHash(): Route {
  const raw = window.location.hash.replace(/^#\/?/, '').split('?')[0];
  return (ROUTES as string[]).includes(raw) ? (raw as Route) : 'tutor';
}

export function navigate(route: Route): void {
  if (parseHash() === route) {
    window.dispatchEvent(new HashChangeEvent('hashchange'));
    return;
  }
  window.location.hash = `#/${route}`;
}

export function useRoute(): [Route, (route: Route) => void] {
  const [route, setRoute] = useState<Route>(() => (typeof window === 'undefined' ? 'tutor' : parseHash()));

  useEffect(() => {
    const onChange = () => setRoute(parseHash());
    window.addEventListener('hashchange', onChange);
    if (!window.location.hash) {
      window.history.replaceState(null, '', '#/tutor');
    }
    return () => window.removeEventListener('hashchange', onChange);
  }, []);

  const go = useCallback((next: Route) => {
    navigate(next);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, []);

  return [route, go];
}
