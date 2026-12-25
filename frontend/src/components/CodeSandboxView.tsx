import React, { useEffect, useMemo, useRef, useState } from 'react';
import Editor, { type OnMount } from '@monaco-editor/react';
import {
  AlertTriangle,
  BookOpen,
  Check,
  CheckCircle2,
  ChevronRight,
  Clock3,
  Copy,
  FileCode2,
  Loader2,
  MessageSquareText,
  Play,
  RotateCcw,
  Send,
  Sparkles,
  Square,
  Terminal,
  TestTube2,
  Trash2,
  X,
  XCircle,
} from 'lucide-react';
import confetti from 'canvas-confetti';
import type { ChatMessage, CodingTask, Route, SandboxResponse } from '../lib/types';
import { askTutor, getCodingTasks, runCodeSubmission, streamTutor } from '../lib/api';
import { DEFAULT_TASKS } from '../lib/defaultTasks';
import { learningStore, useLearning } from '../lib/learningStore';
import { usePreferences } from '../lib/preferences';
import { cn, copyText, formatRelativeTime, uid } from '../lib/utils';
import { MathRenderer } from './MathRenderer';
import { Badge } from './ui/Badge';
import { Button } from './ui/Button';
import { Modal } from './ui/Modal';
import { useToast } from './ui/Toast';

interface CodeSandboxViewProps {
  selectedModel: string;
  activeTaskId?: string;
  onSelectTaskId?: (taskId: string) => void;
  onNavigate: (route: Route) => void;
}

type MonacoEditor = Parameters<OnMount>[0];
type MonacoInstance = Parameters<OnMount>[1];

const DRAFT_KEY = 'ensia-code-drafts-v1';

const TASK_CHAPTER_MAP: Record<string, number> = {
  task_01_bpe: 2,
  task_02_attention: 9,
  task_03_perplexity: 3,
};

function readDrafts(): Record<string, string> {
  try {
    const raw = window.localStorage.getItem(DRAFT_KEY);
    return raw ? JSON.parse(raw) : {};
  } catch {
    return {};
  }
}

function writeDraft(taskId: string, code: string) {
  try {
    const drafts = readDrafts();
    drafts[taskId] = code;
    window.localStorage.setItem(DRAFT_KEY, JSON.stringify(drafts));
  } catch {
    /* drafts are a convenience, not a requirement */
  }
}

function shortTaskTitle(title: string): string {
  return title.replace(/^Assignment\s+\d+:\s*/i, '');
}

function chapterNumberFromTask(task?: CodingTask): number | null {
  if (!task) return null;
  if (TASK_CHAPTER_MAP[task.id]) return TASK_CHAPTER_MAP[task.id];
  const m = task.chapter?.match(/Chapter\s+(\d+)/i);
  return m ? Number(m[1]) : null;
}

export const CodeSandboxView: React.FC<CodeSandboxViewProps> = ({
  selectedModel,
  activeTaskId,
  onSelectTaskId,
  onNavigate,
}) => {
  const learning = useLearning();
  const preferences = usePreferences();
  const toast = useToast();

  const [tasks, setTasks] = useState<CodingTask[]>(DEFAULT_TASKS);
  const [tasksError, setTasksError] = useState<string | null>(null);
  const [selectedTaskId, setSelectedTaskId] = useState<string>(activeTaskId || 'task_02_attention');
  const [code, setCode] = useState(() => {
    const initialId = activeTaskId || 'task_02_attention';
    const initialTask = DEFAULT_TASKS.find((t) => t.id === initialId) || DEFAULT_TASKS[0];
    return readDrafts()[initialId] ?? initialTask.starter_code;
  });
  const [running, setRunning] = useState(false);
  const [execResult, setExecResult] = useState<SandboxResponse | null>(null);
  const [runError, setRunError] = useState<string | null>(null);
  const [resetOpen, setResetOpen] = useState(false);
  const [leftTab, setLeftTab] = useState<'chat' | 'spec'>('chat');
  const [consoleTab, setConsoleTab] = useState<'console' | 'diagnosis' | 'history'>('console');
  const [elapsed, setElapsed] = useState(0);

  // Left-panel coding tutor chatbot state (keyed by taskId)
  const [chatByTask, setChatByTask] = useState<Record<string, ChatMessage[]>>({});
  const [chatInput, setChatInput] = useState('');
  const [chatBusy, setChatBusy] = useState(false);
  const [includeCodeContext, setIncludeCodeContext] = useState(true);
  const chatAbortRef = useRef<AbortController | null>(null);
  const chatEndRef = useRef<HTMLDivElement | null>(null);

  const timerRef = useRef<number | null>(null);
  const handleRunRef = useRef<() => void>(() => {});
  const editorRef = useRef<MonacoEditor | null>(null);
  const monacoRef = useRef<MonacoInstance | null>(null);
  const decorationIdsRef = useRef<string[]>([]);

  useEffect(() => {
    if (activeTaskId && activeTaskId !== selectedTaskId) {
      setSelectedTaskId(activeTaskId);
      const target = tasks.find((t) => t.id === activeTaskId);
      if (target) {
        setCode(readDrafts()[target.id] ?? target.starter_code);
        setExecResult(null);
        setRunError(null);
      }
    }
  }, [activeTaskId, selectedTaskId, tasks]);

  useEffect(() => {
    let cancelled = false;
    getCodingTasks()
      .then((data) => {
        if (cancelled || !data || data.length === 0) return;
        setTasks(data);
        const current = data.find((task) => task.id === selectedTaskId) || data[0];
        if (current) {
          setSelectedTaskId(current.id);
          setCode(readDrafts()[current.id] ?? current.starter_code);
        }
        setTasksError(null);
      })
      .catch((error: any) => {
        if (cancelled) return;
        setTasksError(error?.message || 'Local backend offline. Using preloaded assignment specs.');
      });
    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    if (!selectedTaskId || !code) return;
    writeDraft(selectedTaskId, code);
  }, [selectedTaskId, code]);

  useEffect(() => {
    if (!running) {
      if (timerRef.current) window.clearInterval(timerRef.current);
      timerRef.current = null;
      setElapsed(0);
      return;
    }
    const started = Date.now();
    timerRef.current = window.setInterval(() => setElapsed((Date.now() - started) / 1000), 100);
    return () => {
      if (timerRef.current) window.clearInterval(timerRef.current);
      timerRef.current = null;
    };
  }, [running]);

  const currentTask = tasks.find((task) => task.id === selectedTaskId) || tasks[0];
  const execution = execResult?.execution;

  // Derive the failing line number from top-level error_line or first failing test detail
  const errorLine = useMemo(() => {
    if (!execution || execution.success) return null;
    if (typeof execution.error_line === 'number' && execution.error_line > 0) {
      return execution.error_line;
    }
    const detailWithLine = execution.details?.find(
      (d) => d.status !== 'PASSED' && typeof d.line === 'number' && d.line > 0,
    );
    return detailWithLine?.line ?? null;
  }, [execution]);

  // Apply / clear Monaco red line highlight whenever errorLine changes
  useEffect(() => {
    const editor = editorRef.current;
    const monaco = monacoRef.current;
    if (!editor || !monaco) return;

    if (!errorLine) {
      decorationIdsRef.current = editor.deltaDecorations(decorationIdsRef.current, []);
      return;
    }

    const model = editor.getModel();
    const maxLine = model ? model.getLineCount() : errorLine;
    const safeLine = Math.max(1, Math.min(errorLine, maxLine));
    const failingDetail = execution?.details?.find((d) => d.line === errorLine && d.status !== 'PASSED');
    const hoverText = failingDetail?.message || execution?.error_type || 'Execution failed on this line';

    decorationIdsRef.current = editor.deltaDecorations(decorationIdsRef.current, [
      {
        range: new monaco.Range(safeLine, 1, safeLine, 1),
        options: {
          isWholeLine: true,
          className: 'monaco-error-line',
          glyphMarginClassName: 'monaco-error-glyph',
          hoverMessage: { value: `**${execution?.error_type || 'Error'} (Line ${safeLine})**\n\n${hoverText}` },
        },
      },
    ]);
    editor.revealLineInCenter(safeLine);
  }, [errorLine, execution]);

  const clearErrorDecorations = () => {
    if (editorRef.current && decorationIdsRef.current.length > 0) {
      decorationIdsRef.current = editorRef.current.deltaDecorations(decorationIdsRef.current, []);
    }
  };

  const jumpToLine = (line: number) => {
    const editor = editorRef.current;
    if (!editor || line < 1) return;
    editor.revealLineInCenter(line);
    editor.setPosition({ lineNumber: line, column: 1 });
    editor.focus();
  };

  const latestByTask = useMemo(() => {
    const map = new Map<string, { success: boolean; passed: number; total: number }>();
    for (const attempt of learning.codeAttempts) {
      if (!map.has(attempt.taskId)) map.set(attempt.taskId, attempt);
    }
    return map;
  }, [learning.codeAttempts]);

  const activeMessages = useMemo(
    () => (currentTask ? chatByTask[currentTask.id] ?? [] : []),
    [chatByTask, currentTask],
  );

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [activeMessages]);

  const handleTaskChange = (task: CodingTask) => {
    setSelectedTaskId(task.id);
    onSelectTaskId?.(task.id);
    setExecResult(null);
    setRunError(null);
    clearErrorDecorations();
    setCode(readDrafts()[task.id] ?? task.starter_code);
    setConsoleTab('console');
  };

  const handleReset = () => {
    if (!currentTask) return;
    setCode(currentTask.starter_code);
    setExecResult(null);
    setRunError(null);
    clearErrorDecorations();
    setResetOpen(false);
    writeDraft(currentTask.id, currentTask.starter_code);
    toast.info('Starter code restored', shortTaskTitle(currentTask.title));
  };

  const handleRun = async () => {
    if (!currentTask || running) return;
    setRunning(true);
    setExecResult(null);
    setRunError(null);
    clearErrorDecorations();
    setConsoleTab('console');
    try {
      const result = await runCodeSubmission(currentTask.id, code, selectedModel, {
        request_ai_diagnosis: false,
        student_id: preferences.studentId,
      });
      setExecResult(result);
      learningStore.recordCodeAttempt({
        taskId: currentTask.id,
        taskTitle: shortTaskTitle(currentTask.title),
        passed: result.execution.passed,
        total: result.execution.total,
        success: result.execution.success,
      });
      if (result.execution.success && result.execution.passed === result.execution.total) {
        confetti({ particleCount: 90, spread: 70, origin: { y: 0.65 }, colors: ['#7b78ff', '#7dd3fc', '#4ade80'] });
        toast.success('All tests passed', `${result.execution.passed}/${result.execution.total} assertions · ${result.execution.elapsed_seconds}s`);
      } else {
        const lineInfo = result.execution.error_line ? ` (line ${result.execution.error_line})` : '';
        toast.info(`Tests failed${lineInfo}`, 'Check the test checklist, highlighted line, or ask the coding tutor.');
        if (result.ai_diagnosis && !result.execution.details?.length) {
          setConsoleTab('diagnosis');
        }
      }
    } catch (error: any) {
      setRunError(error?.message || 'Execution failed. Ensure the FastAPI backend is running.');
      toast.error('Execution failed', error?.message || 'Check the backend connection.');
    } finally {
      setRunning(false);
    }
  };

  handleRunRef.current = handleRun;

  const updateTaskMessages = (taskId: string, updater: (prev: ChatMessage[]) => ChatMessage[]) => {
    setChatByTask((prev) => ({
      ...prev,
      [taskId]: updater(prev[taskId] ?? []),
    }));
  };

  const sendCodingQuestion = async (rawQuestion?: string) => {
    if (!currentTask || chatBusy) return;
    const text = (rawQuestion ?? chatInput).trim();
    if (!text) return;

    const taskId = currentTask.id;
    const chapterNum = chapterNumberFromTask(currentTask);
    const sessionId = `sandbox:${preferences.studentId}:${taskId}`;

    if (!rawQuestion) setChatInput('');

    const userMsg: ChatMessage = {
      id: uid('cu'),
      role: 'user',
      content: text,
      timestamp: new Date().toISOString(),
    };
    const assistantId = uid('ca');
    const assistantMsg: ChatMessage = {
      id: uid('ca'),
      role: 'assistant',
      content: '',
      timestamp: new Date().toISOString(),
      status: 'streaming',
    };

    updateTaskMessages(taskId, (prev) => [...prev, userMsg, assistantMsg]);
    setLeftTab('chat');
    setChatBusy(true);

    // Build grounded prompt with task context + optional code/error context so Malak's RAG tutor sees full context
    const parts = [
      `Coding Lab Assignment: ${currentTask.title} (${currentTask.chapter})`,
      `Student question: ${text}`,
    ];
    if (includeCodeContext) {
      parts.push(`Current solution.py:\n\`\`\`python\n${code}\n\`\`\``);
      if (execution && !execution.success) {
        parts.push(
          `Latest test run (${execution.passed}/${execution.total} passed${errorLine ? `, error on line ${errorLine}` : ''}):\n${execution.output.slice(0, 1200)}`,
        );
      }
    }
    const promptForTutor = parts.join('\n\n');

    const controller = new AbortController();
    chatAbortRef.current = controller;

    try {
      const modelToUse = preferences.model || selectedModel;
      if (preferences.streaming) {
        const res = await streamTutor(
          promptForTutor,
          {
            model: modelToUse,
            chapter_filter: chapterNum,
            top_k: preferences.retrievalDepth,
            session_id: sessionId,
            student_id: preferences.studentId,
          },
          {
            signal: controller.signal,
            onCitations: (citations) => {
              updateTaskMessages(taskId, (prev) =>
                prev.map((m) => (m.id === assistantId ? { ...m, citations } : m)),
              );
            },
            onToken: (_token, fullText) => {
              updateTaskMessages(taskId, (prev) =>
                prev.map((m) => (m.id === assistantId ? { ...m, content: fullText } : m)),
              );
            },
          },
        );
        updateTaskMessages(taskId, (prev) =>
          prev.map((m) =>
            m.id === assistantId
              ? { ...m, content: res.answer || m.content || 'No response received.', citations: res.citations, status: 'done' }
              : m,
          ),
        );
      } else {
        const res = await askTutor(promptForTutor, {
          model: modelToUse,
          chapter_filter: chapterNum,
          top_k: preferences.retrievalDepth,
          session_id: sessionId,
          student_id: preferences.studentId,
        });
        updateTaskMessages(taskId, (prev) =>
          prev.map((m) =>
            m.id === assistantId ? { ...m, content: res.answer, citations: res.citations, status: 'done' } : m,
          ),
        );
      }
    } catch (err: any) {
      if (err?.name === 'AbortError') {
        updateTaskMessages(taskId, (prev) =>
          prev.map((m) => (m.id === assistantId ? { ...m, status: 'done' } : m)),
        );
      } else {
        updateTaskMessages(taskId, (prev) =>
          prev.map((m) =>
            m.id === assistantId
              ? { ...m, content: err?.message || 'Could not reach the tutor endpoint.', status: 'error' }
              : m,
          ),
        );
      }
    } finally {
      chatAbortRef.current = null;
      setChatBusy(false);
    }
  };

  const testPct = execution && execution.total > 0 ? (execution.passed / execution.total) * 100 : 0;

  return (
    <div className="mx-auto flex min-h-[calc(100vh-52px)] w-full max-w-[1600px] flex-col p-3 sm:p-4 md:h-[calc(100vh-52px)] lg:p-5">
      {/* Top Header */}
      <div className="mb-3 flex shrink-0 flex-col justify-between gap-2 sm:flex-row sm:items-center">
        <div>
          <div className="flex items-center gap-2">
            <span className="label-caps">Coding lab</span>
            <span className="h-1 w-1 rounded-full bg-subtle/60" />
            <span className="font-mono text-[10px] text-subtle">Python 3 · AST guard · Isolated subprocess</span>
          </div>
          <h1 className="text-[19px] font-semibold tracking-[-0.03em] text-ink sm:text-[21px]">
            {currentTask ? shortTaskTitle(currentTask.title) : 'Interactive Python Lab'}
          </h1>
        </div>
        <div className="flex items-center gap-2">
          <Button variant="ghost" size="sm" onClick={() => onNavigate('library')} trailing={<ChevronRight className="h-3.5 w-3.5" />}>
            Course library
          </Button>
        </div>
      </div>

      {tasksError && (
        <div className="mb-3 flex shrink-0 items-start gap-2.5 rounded-lg border border-warning/20 bg-warning/[0.05] px-3.5 py-2 text-[11px] text-muted">
          <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0 text-warning" />
          <span>Local backend server is currently offline. Viewing preloaded course assignments. Start FastAPI to run test suites.</span>
        </div>
      )}

      {/* 2-Column Split: Left AI Tutor Chatbot + Spec (5 cols), Right Monaco Editor + Submit + Tests (7 cols) */}
      <div className="grid min-h-0 flex-1 grid-cols-1 gap-3.5 md:grid-cols-12">
        {/* Left Column: Assignment Switcher + Coding Chatbot / Specification */}
        <section className="flex min-h-[380px] flex-col gap-3 md:col-span-5 md:min-h-0">
          {/* Compact Assignment Switcher */}
          <div className="surface-card shrink-0 p-2.5">
            <div className="mb-1.5 flex items-center justify-between px-1">
              <span className="label-caps">Assignments</span>
              <span className="font-mono text-[9px] text-subtle">{tasks.length} labs</span>
            </div>
            <div className="grid grid-cols-1 gap-1.5 sm:grid-cols-3">
              {tasks.map((task) => {
                const active = task.id === selectedTaskId;
                const latest = latestByTask.get(task.id);
                return (
                  <button
                    key={task.id}
                    type="button"
                    onClick={() => handleTaskChange(task)}
                    className={cn(
                      'focus-ring flex items-center gap-2 rounded-lg border px-2.5 py-2 text-left transition-colors',
                      active
                        ? 'border-accent/40 bg-accent/[0.08]'
                        : 'border-line/70 bg-surface2/30 hover:border-line hover:bg-surface2/60',
                    )}
                  >
                    <span
                      className={cn(
                        'flex h-5 w-5 shrink-0 items-center justify-center rounded border text-[9px]',
                        latest?.success
                          ? 'border-success/30 bg-success/10 text-success'
                          : active
                            ? 'border-accent/30 bg-accent/15 text-accent-soft'
                            : 'border-line bg-surface text-subtle',
                      )}
                    >
                      {latest?.success ? <Check className="h-3 w-3" /> : <FileCode2 className="h-3 w-3" />}
                    </span>
                    <div className="min-w-0 flex-1">
                      <p className={cn('truncate text-[10.5px] font-medium leading-tight', active ? 'text-ink' : 'text-muted')}>
                        {shortTaskTitle(task.title)}
                      </p>
                      <p className="mt-0.5 truncate font-mono text-[8.5px] text-subtle">{task.difficulty}</p>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Chatbot / Specification Panel */}
          <div className="surface-card flex min-h-0 flex-1 flex-col overflow-hidden">
            <div className="flex h-10 shrink-0 items-center justify-between border-b border-line px-3">
              <div className="flex items-center gap-1">
                <button
                  type="button"
                  onClick={() => setLeftTab('chat')}
                  className={cn(
                    'focus-ring flex h-7 items-center gap-1.5 rounded-md px-2.5 text-[11px] font-medium transition-colors',
                    leftTab === 'chat' ? 'bg-white/[0.08] text-ink' : 'text-subtle hover:text-muted',
                  )}
                >
                  <MessageSquareText className="h-3.5 w-3.5 text-accent-soft" />
                  <span>Coding tutor</span>
                  {activeMessages.length > 0 && (
                    <span className="rounded bg-white/[0.06] px-1 font-mono text-[8.5px] text-subtle">
                      {Math.ceil(activeMessages.length / 2)}
                    </span>
                  )}
                </button>
                <button
                  type="button"
                  onClick={() => setLeftTab('spec')}
                  className={cn(
                    'focus-ring flex h-7 items-center gap-1.5 rounded-md px-2.5 text-[11px] font-medium transition-colors',
                    leftTab === 'spec' ? 'bg-white/[0.08] text-ink' : 'text-subtle hover:text-muted',
                  )}
                >
                  <BookOpen className="h-3.5 w-3.5 text-cyan" />
                  <span>Specification</span>
                </button>
              </div>

              {leftTab === 'chat' && activeMessages.length > 0 && (
                <button
                  type="button"
                  onClick={() => currentTask && updateTaskMessages(currentTask.id, () => [])}
                  className="focus-ring flex h-6 items-center gap-1 rounded px-1.5 text-[10px] text-subtle hover:text-ink"
                  title="Clear task chat"
                >
                  <Trash2 className="h-3 w-3" />
                </button>
              )}
            </div>

            {leftTab === 'chat' ? (
              <>
                <div className="min-h-0 flex-1 space-y-3 overflow-y-auto p-3.5">
                  {activeMessages.length === 0 ? (
                    <div className="space-y-3 py-2">
                      {currentTask && (
                        <div className="rounded-xl border border-line bg-surface2/35 p-3 text-[11px] leading-relaxed text-muted">
                          <p className="mb-1 text-[10px] font-semibold uppercase tracking-wider text-subtle">
                            Active goal · {currentTask.chapter}
                          </p>
                          <p className="line-clamp-3">{currentTask.description}</p>
                        </div>
                      )}
                      <div className="space-y-1.5">
                        <p className="text-[10px] font-medium uppercase tracking-wider text-subtle">Ask the coding tutor</p>
                        {[
                          'Explain the math and expected function inputs/outputs for this assignment.',
                          'Help me debug my current solution without giving away the entire file.',
                          'What edge cases do the unit tests check?',
                        ].map((prompt) => (
                          <button
                            key={prompt}
                            type="button"
                            onClick={() => void sendCodingQuestion(prompt)}
                            className="focus-ring block w-full rounded-lg border border-line bg-surface2/30 px-3 py-2 text-left text-[11px] text-muted transition-colors hover:border-line-strong hover:bg-surface2/60 hover:text-ink"
                          >
                            {prompt}
                          </button>
                        ))}
                      </div>
                    </div>
                  ) : (
                    activeMessages.map((msg) => (
                      <div
                        key={msg.id}
                        className={cn(
                          'rounded-xl border px-3.5 py-2.5 text-[12px]',
                          msg.role === 'user'
                            ? 'ml-6 border-accent/25 bg-accent/[0.08] text-ink'
                            : msg.status === 'error'
                              ? 'border-danger/30 bg-danger/[0.06] text-danger'
                              : 'mr-2 border-line bg-surface2/40 text-muted',
                        )}
                      >
                        <div className="mb-1 flex items-center justify-between text-[9.5px] uppercase tracking-wider text-subtle">
                          <span>{msg.role === 'user' ? 'You' : 'AI Coding Tutor'}</span>
                          {msg.status === 'streaming' && <span className="text-accent-soft">streaming…</span>}
                        </div>
                        {msg.role === 'user' ? (
                          <p className="whitespace-pre-wrap leading-relaxed">{msg.content}</p>
                        ) : (
                          <MathRenderer
                            content={msg.content || (msg.status === 'streaming' ? 'Thinking…' : '')}
                            className="prose-ensia text-[12px]"
                          />
                        )}
                        {msg.citations && msg.citations.length > 0 && (
                          <div className="mt-2 flex flex-wrap gap-1 border-t border-line/70 pt-2">
                            {msg.citations.slice(0, 3).map((c, idx) => (
                              <span
                                key={`${c.document}-${idx}`}
                                className="rounded border border-line bg-surface px-1.5 py-0.5 font-mono text-[9px] text-subtle"
                              >
                                {c.citation}
                              </span>
                            ))}
                          </div>
                        )}
                      </div>
                    ))
                  )}
                  <div ref={chatEndRef} />
                </div>

                {/* Chat Composer */}
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    void sendCodingQuestion();
                  }}
                  className="shrink-0 border-t border-line bg-surface2/25 p-3"
                >
                  <div className="mb-2 flex items-center justify-between gap-2 text-[10px] text-subtle">
                    <label className="flex cursor-pointer items-center gap-1.5">
                      <input
                        type="checkbox"
                        checked={includeCodeContext}
                        onChange={(e) => setIncludeCodeContext(e.target.checked)}
                        className="rounded border-line bg-surface accent-accent"
                      />
                      <span>Share current code & test errors with tutor</span>
                    </label>
                    {errorLine && (
                      <button
                        type="button"
                        onClick={() => void sendCodingQuestion(`Why is line ${errorLine} failing in my code?`)}
                        className="font-mono text-[9.5px] text-danger hover:underline"
                      >
                        Ask about line {errorLine}
                      </button>
                    )}
                  </div>
                  <div className="flex items-end gap-2">
                    <textarea
                      rows={2}
                      value={chatInput}
                      onChange={(e) => setChatInput(e.target.value)}
                      onKeyDown={(e) => {
                        if (e.key === 'Enter' && !e.shiftKey) {
                          e.preventDefault();
                          void sendCodingQuestion();
                        }
                      }}
                      placeholder="Ask about shapes, math, or a failing test…"
                      className="focus-ring min-h-[42px] flex-1 resize-none rounded-lg border border-line bg-[#0b0b0f] px-3 py-2 text-[12px] text-ink placeholder:text-subtle"
                    />
                    {chatBusy ? (
                      <Button
                        type="button"
                        size="sm"
                        variant="outline"
                        onClick={() => chatAbortRef.current?.abort()}
                        leading={<Square className="h-3 w-3" />}
                      >
                        Stop
                      </Button>
                    ) : (
                      <Button
                        type="submit"
                        size="sm"
                        variant="primary"
                        disabled={!chatInput.trim()}
                        leading={<Send className="h-3.5 w-3.5" />}
                      >
                        Ask
                      </Button>
                    )}
                  </div>
                </form>
              </>
            ) : currentTask ? (
              <>
                <div className="min-h-0 flex-1 overflow-y-auto p-4 text-[12px] leading-relaxed text-muted">
                  <div className="mb-3 flex flex-wrap items-center gap-1.5">
                    <Badge variant="cyan" dot>Python / PyTorch</Badge>
                    <Badge variant="outline">{currentTask.chapter}</Badge>
                    {latestByTask.get(currentTask.id) && (
                      <Badge variant={latestByTask.get(currentTask.id)?.success ? 'success' : 'danger'}>
                        {latestByTask.get(currentTask.id)?.passed}/{latestByTask.get(currentTask.id)?.total} passed
                      </Badge>
                    )}
                  </div>
                  <MathRenderer content={currentTask.description} />
                </div>
                <div className="flex shrink-0 items-center justify-between border-t border-line bg-surface2/25 px-3.5 py-2.5">
                  <span className="font-mono text-[9.5px] text-subtle">Restore assignment boilerplate</span>
                  <Button size="xs" variant="outline" onClick={() => setResetOpen(true)} leading={<RotateCcw className="h-3 w-3" />}>
                    Reset code
                  </Button>
                </div>
              </>
            ) : null}
          </div>
        </section>

        {/* Right Column: Monaco Editor + Submit + Test Output Checklist (7 cols) */}
        <section className="flex min-h-[520px] flex-col gap-3 md:col-span-7 md:min-h-0">
          <div className="surface-card flex min-h-0 flex-1 flex-col overflow-hidden">
            {/* Editor Toolbar */}
            <div className="flex h-10 shrink-0 items-center justify-between border-b border-line bg-[#101015] px-3.5">
              <div className="flex items-center gap-2">
                <div className="flex gap-1" aria-hidden>
                  <span className="h-1.5 w-1.5 rounded-full bg-[#34343d]" />
                  <span className="h-1.5 w-1.5 rounded-full bg-[#34343d]" />
                  <span className="h-1.5 w-1.5 rounded-full bg-[#34343d]" />
                </div>
                <span className="font-mono text-[11px] font-medium text-ink">solution.py</span>
                <span className="flex items-center gap-1 font-mono text-[9.5px] text-subtle">
                  <span className="h-1.5 w-1.5 rounded-full bg-accent/60" />
                  draft saved
                </span>
                {errorLine && (
                  <button
                    type="button"
                    onClick={() => jumpToLine(errorLine)}
                    className="rounded border border-danger/35 bg-danger/10 px-1.5 py-0.5 font-mono text-[9px] text-danger hover:bg-danger/20"
                  >
                    Line {errorLine} error
                  </button>
                )}
              </div>
              <div className="flex items-center gap-2">
                <Button size="xs" variant="ghost" onClick={() => setResetOpen(true)} leading={<RotateCcw className="h-3 w-3" />}>
                  Reset
                </Button>
                <Button size="xs" variant="primary" onClick={handleRun} loading={running} leading={!running ? <Play className="h-3 w-3" /> : undefined}>
                  {running ? `Submitting ${elapsed.toFixed(1)}s` : 'Submit (⌘↵)'}
                </Button>
              </div>
            </div>

            {/* Monaco Editor */}
            <div className="min-h-[280px] flex-1 bg-[#0b0b0f]">
              <Editor
                height="100%"
                language="python"
                theme="ensia-dark"
                value={code}
                onChange={(value) => {
                  setCode(value || '');
                  clearErrorDecorations();
                }}
                beforeMount={(monaco) => {
                  monaco.editor.defineTheme('ensia-dark', {
                    base: 'vs-dark',
                    inherit: true,
                    rules: [
                      { token: 'comment', foreground: '5f6072', fontStyle: 'italic' },
                      { token: 'keyword', foreground: '9a97ff' },
                      { token: 'string', foreground: '9ecfa0' },
                      { token: 'number', foreground: 'e3b07a' },
                      { token: 'type', foreground: '7dd3fc' },
                      { token: 'function', foreground: '7dd3fc' },
                    ],
                    colors: {
                      'editor.background': '#0b0b0f',
                      'editor.foreground': '#c9c9d4',
                      'editorLineNumber.foreground': '#3f3f4b',
                      'editorLineNumber.activeForeground': '#8b8b99',
                      'editor.lineHighlightBackground': '#111117',
                      'editor.selectionBackground': '#2a2850',
                      'editorCursor.foreground': '#7b78ff',
                      'editorIndentGuide.background1': '#1b1b23',
                      'editorIndentGuide.activeBackground1': '#2d2d38',
                      'editorWidget.background': '#141419',
                      'editorSuggestWidget.background': '#141419',
                      'editorSuggestWidget.border': '#30303a',
                    },
                  });
                }}
                onMount={(editor, monaco) => {
                  editorRef.current = editor;
                  monacoRef.current = monaco;
                  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => {
                    handleRunRef.current();
                  });
                  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyB, () => {
                    window.dispatchEvent(
                      new KeyboardEvent('keydown', {
                        key: 'b',
                        code: 'KeyB',
                        ctrlKey: true,
                        metaKey: true,
                        bubbles: true,
                      }),
                    );
                  });
                }}
                options={{
                  fontSize: 12.5,
                  lineHeight: 21,
                  fontFamily: 'Geist Mono, JetBrains Mono, monospace',
                  fontLigatures: true,
                  glyphMargin: true,
                  minimap: { enabled: false },
                  scrollBeyondLastLine: false,
                  smoothScrolling: true,
                  cursorBlinking: 'smooth',
                  cursorSmoothCaretAnimation: 'on',
                  renderLineHighlight: 'all',
                  padding: { top: 12, bottom: 12 },
                  tabSize: 4,
                  wordWrap: 'on',
                  automaticLayout: true,
                  overviewRulerBorder: false,
                  hideCursorInOverviewRuler: true,
                  scrollbar: { verticalScrollbarSize: 8, horizontalScrollbarSize: 8 },
                  guides: { bracketPairs: true, indentation: true },
                }}
              />
            </div>

            {/* Workbench Console Drawer with Tabs */}
            <div className="flex h-[210px] shrink-0 flex-col border-t border-line bg-[#0c0c10]">
              <div className="flex h-9 shrink-0 items-center justify-between border-b border-line bg-[#101015] px-3">
                <div className="flex items-center gap-1">
                  <button
                    type="button"
                    onClick={() => setConsoleTab('console')}
                    className={cn(
                      'focus-ring flex h-6 items-center gap-1.5 rounded-md px-2 text-[10.5px] font-medium transition-colors',
                      consoleTab === 'console' ? 'bg-white/[0.08] text-ink' : 'text-subtle hover:text-muted',
                    )}
                  >
                    <Terminal className="h-3 w-3" />
                    <span>Tests & output</span>
                    {execution && (
                      <span className={cn('rounded px-1 font-mono text-[8.5px]', execution.success ? 'bg-success/20 text-success' : 'bg-danger/20 text-danger')}>
                        {execution.passed}/{execution.total}
                      </span>
                    )}
                  </button>

                  <button
                    type="button"
                    onClick={() => setConsoleTab('diagnosis')}
                    className={cn(
                      'focus-ring flex h-6 items-center gap-1.5 rounded-md px-2 text-[10.5px] font-medium transition-colors',
                      consoleTab === 'diagnosis' ? 'bg-white/[0.08] text-ink' : 'text-subtle hover:text-muted',
                    )}
                  >
                    <Sparkles className="h-3 w-3 text-accent-soft" />
                    <span>AI diagnosis</span>
                    {execResult?.ai_diagnosis && (
                      <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-accent" />
                    )}
                  </button>

                  <button
                    type="button"
                    onClick={() => setConsoleTab('history')}
                    className={cn(
                      'focus-ring flex h-6 items-center gap-1.5 rounded-md px-2 text-[10.5px] font-medium transition-colors',
                      consoleTab === 'history' ? 'bg-white/[0.08] text-ink' : 'text-subtle hover:text-muted',
                    )}
                  >
                    <Clock3 className="h-3 w-3" />
                    <span>History</span>
                    {learning.codeAttempts.length > 0 && (
                      <span className="rounded bg-white/[0.06] px-1 font-mono text-[8.5px] text-subtle">
                        {learning.codeAttempts.length}
                      </span>
                    )}
                  </button>
                </div>

                {execution && consoleTab === 'console' && (
                  <div className="flex items-center gap-2 text-[9px] text-subtle">
                    <span className="font-mono">{execution.elapsed_seconds}s</span>
                    {execution.returncode != null && (
                      <>
                        <span aria-hidden>·</span>
                        <span className="font-mono">exit {execution.returncode}</span>
                      </>
                    )}
                    <button
                      type="button"
                      onClick={async () => {
                        const ok = await copyText(execution.output || '');
                        toast.push(ok ? 'success' : 'error', ok ? 'Output copied' : 'Could not copy output');
                      }}
                      className="focus-ring flex h-5 w-5 items-center justify-center rounded text-subtle hover:text-ink"
                      aria-label="Copy output"
                    >
                      <Copy className="h-2.5 w-2.5" />
                    </button>
                  </div>
                )}
              </div>

              {/* Tab Content */}
              <div className="min-h-0 flex-1 overflow-y-auto p-3 font-mono text-[11px] leading-relaxed">
                {consoleTab === 'console' && (
                  <>
                    {running ? (
                      <div className="space-y-2 py-2">
                        <div className="flex items-center gap-2 text-muted">
                          <Loader2 className="h-3.5 w-3.5 animate-spin text-accent" />
                          Running submission in isolated subprocess…
                        </div>
                        <p className="text-subtle">$ python3 -m unittest · AST guard · timeout 6.0s</p>
                        <div className="flex items-center gap-1.5 text-subtle">
                          <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-accent" />
                          {elapsed.toFixed(1)}s elapsed
                        </div>
                      </div>
                    ) : runError ? (
                      <div className="flex items-start gap-2 text-danger">
                        <XCircle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                        <span className="text-muted">{runError}</span>
                      </div>
                    ) : execution ? (
                      <div className="space-y-2.5">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <div className={cn('flex items-center gap-1.5 font-medium', execution.success ? 'text-success' : 'text-danger')}>
                            {execution.success ? <CheckCircle2 className="h-3.5 w-3.5" /> : <XCircle className="h-3.5 w-3.5" />}
                            {execution.success ? 'All assertions passed' : execution.error_type || 'Assertions failed'}
                            {errorLine && <span className="ml-1 text-[10px] opacity-80">· line {errorLine}</span>}
                          </div>
                          <div className="flex items-center gap-2">
                            <div className="h-1.5 w-28 overflow-hidden rounded-full bg-white/[0.06]">
                              <div className={cn('h-full rounded-full', execution.success ? 'bg-success' : 'bg-danger')} style={{ width: `${testPct}%` }} />
                            </div>
                            <span className="text-[9.5px] text-subtle">{execution.passed}/{execution.total} tests</span>
                            {!execution.success && (
                              <button
                                type="button"
                                onClick={() => void sendCodingQuestion('Help me fix the failing test in my current code.')}
                                className="rounded border border-accent/35 bg-accent/10 px-2 py-0.5 font-sans text-[10px] text-accent-soft hover:bg-accent/20"
                              >
                                Ask tutor to debug
                              </button>
                            )}
                          </div>
                        </div>

                        {execResult?.intrusion?.flagged && (
                          <div className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-danger/35 bg-danger/10 px-2.5 py-1.5 font-sans text-[10.5px] text-danger">
                            <span className="flex items-center gap-1.5">
                              <AlertTriangle className="h-3.5 w-3.5 shrink-0" />
                              <span>{execResult.intrusion.message}</span>
                            </span>
                            {(execResult.intrusion.rate_limited || execResult.intrusion.blocked) && (
                              <Badge variant="danger">
                                {execResult.intrusion.blocked ? 'Blocked' : 'Rate-limited'}
                              </Badge>
                            )}
                          </div>
                        )}

                        {/* Per-test checklist from execution.details */}
                        {execution.details && execution.details.length > 0 && (
                          <div className="space-y-1 font-sans">
                            {execution.details.map((item, idx) => {
                              const passed = item.status === 'PASSED';
                              return (
                                <div
                                  key={`${item.name}-${idx}`}
                                  className={cn(
                                    'flex items-start justify-between gap-2 rounded-lg border px-2.5 py-1.5 text-[11px]',
                                    passed
                                      ? 'border-success/20 bg-success/[0.04]'
                                      : 'border-danger/25 bg-danger/[0.05]',
                                  )}
                                >
                                  <div className="flex min-w-0 items-start gap-2">
                                    {passed ? (
                                      <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-success" />
                                    ) : (
                                      <XCircle className="mt-0.5 h-3.5 w-3.5 shrink-0 text-danger" />
                                    )}
                                    <div className="min-w-0">
                                      <p className="font-mono text-[10.5px] font-medium text-ink">{item.name}</p>
                                      {item.message && !passed && (
                                        <p className="mt-0.5 whitespace-pre-wrap text-[10px] text-muted">{item.message}</p>
                                      )}
                                    </div>
                                  </div>
                                  {typeof item.line === 'number' && item.line > 0 && (
                                    <button
                                      type="button"
                                      onClick={() => jumpToLine(item.line!)}
                                      className="shrink-0 rounded border border-danger/30 bg-danger/10 px-1.5 py-0.5 font-mono text-[9px] text-danger hover:bg-danger/20"
                                    >
                                      line {item.line}
                                    </button>
                                  )}
                                </div>
                              );
                            })}
                          </div>
                        )}

                        <pre className="whitespace-pre-wrap rounded-lg border border-line/60 bg-black/30 p-2.5 text-[10.5px] text-[#9a9aac]">
                          {execution.output || 'No stdout/stderr was produced.'}
                        </pre>
                      </div>
                    ) : (
                      <div className="flex h-full flex-col items-center justify-center gap-1.5 py-4 text-center">
                        <TestTube2 className="h-4 w-4 text-subtle/70" />
                        <p className="text-[10px] text-subtle">Click "Submit" or press ⌘↵ to test your implementation.</p>
                        <p className="text-[9px] text-subtle/70">Subprocess evaluates against unit assertions with AST checks and a 6s timeout.</p>
                      </div>
                    )}
                  </>
                )}

                {consoleTab === 'diagnosis' && (
                  <div className="font-sans">
                    {execResult?.ai_diagnosis ? (
                      <MathRenderer content={execResult.ai_diagnosis} className="prose-ensia text-[12px]" />
                    ) : execResult?.execution.success ? (
                      <div className="rounded-lg border border-success/20 bg-success/[0.05] p-3 text-[11px] text-success">
                        <div className="flex items-center gap-2 font-medium">
                          <CheckCircle2 className="h-4 w-4" />
                          Implementation verified
                        </div>
                        <p className="mt-1 text-[10.5px] leading-relaxed text-muted">
                          All test assertions passed cleanly! The diagnostic engine only triggers when tests fail or throw a runtime error.
                        </p>
                      </div>
                    ) : execResult ? (
                      <p className="text-[11px] text-subtle">Tests failed, but no model diagnosis was generated. Review the console traceback or ask the coding tutor on the left.</p>
                    ) : (
                      <div className="flex h-full flex-col items-center justify-center gap-1.5 py-4 text-center">
                        <Sparkles className="h-4 w-4 text-accent-soft" />
                        <p className="text-[11px] text-muted">AI diagnosis will appear here automatically if a test fails.</p>
                        <p className="text-[10px] text-subtle">You can also chat interactively with the coding tutor in the left panel.</p>
                      </div>
                    )}
                  </div>
                )}

                {consoleTab === 'history' && (
                  <div>
                    {learning.codeAttempts.length === 0 ? (
                      <p className="py-4 text-center text-[10.5px] text-subtle">No test runs recorded in this browser session yet.</p>
                    ) : (
                      <div className="space-y-1">
                        {learning.codeAttempts.slice(0, 8).map((attempt) => (
                          <div key={attempt.id} className="flex items-center justify-between gap-2 rounded-md px-2 py-1.5 hover:bg-white/[0.025]">
                            <div className="flex min-w-0 items-center gap-2">
                              <span className={cn('flex h-4 w-4 shrink-0 items-center justify-center rounded', attempt.success ? 'bg-success/15 text-success' : 'bg-danger/15 text-danger')}>
                                {attempt.success ? <Check className="h-2.5 w-2.5" /> : <X className="h-2.5 w-2.5" />}
                              </span>
                              <span className="truncate text-[10.5px] text-muted">{attempt.taskTitle}</span>
                            </div>
                            <div className="flex shrink-0 items-center gap-2 font-mono text-[9px] text-subtle">
                              <span>{attempt.passed}/{attempt.total} tests</span>
                              <span>·</span>
                              <span>{formatRelativeTime(attempt.timestamp)}</span>
                            </div>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                )}
              </div>
            </div>
          </div>
        </section>
      </div>

      <Modal
        open={resetOpen}
        onClose={() => setResetOpen(false)}
        title="Reset to starter code?"
        description="Your current edits for this assignment will be discarded. Other assignments are unaffected."
        size="sm"
        footer={
          <div className="flex justify-end gap-2">
            <Button size="sm" variant="ghost" onClick={() => setResetOpen(false)}>
              Cancel
            </Button>
            <Button size="sm" variant="danger" onClick={handleReset} leading={<RotateCcw className="h-3.5 w-3.5" />}>
              Reset code
            </Button>
          </div>
        }
      >
        <div className="px-5 py-4 text-[11px] text-muted">
          {currentTask ? shortTaskTitle(currentTask.title) : 'No assignment selected'}
        </div>
      </Modal>
    </div>
  );
};
