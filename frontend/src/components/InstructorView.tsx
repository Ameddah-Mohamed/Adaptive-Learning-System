import React, { useCallback, useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  Award,
  BookOpen,
  CheckCircle2,
  ClipboardCheck,
  Code2,
  Database,
  FilePlus2,
  KeyRound,
  Lock,
  LogOut,
  Plus,
  RefreshCw,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
  Trash2,
  Users,
  XCircle,
} from 'lucide-react';
import type { InstructorOverview, Route, UploadQuestionPayload } from '../lib/types';
import {
  getInstructorOverview,
  instructorLogin,
  listInstructorQuestions,
  uploadInstructorQuestion,
  verifyInstructorToken,
} from '../lib/api';
import { CHAPTERS } from '../lib/curriculum';
import { cn, formatRelativeTime } from '../lib/utils';
import { Badge } from './ui/Badge';
import { Button } from './ui/Button';
import { EmptyState } from './ui/EmptyState';
import { ProgressBar } from './ui/Progress';
import { useToast } from './ui/Toast';

interface InstructorViewProps {
  onNavigate: (route: Route) => void;
}

const TOKEN_KEY = 'ensia-instructor-token-v1';
const NAME_KEY = 'ensia-instructor-name-v1';

type DashboardTab = 'mastery' | 'submissions' | 'safety' | 'upload';

export const InstructorView: React.FC<InstructorViewProps> = ({ onNavigate }) => {
  const toast = useToast();

  const [token, setToken] = useState<string | null>(() => {
    try {
      return window.sessionStorage.getItem(TOKEN_KEY);
    } catch {
      return null;
    }
  });
  const [instructorName, setInstructorName] = useState<string>(() => {
    try {
      return window.sessionStorage.getItem(NAME_KEY) || 'Course Instructor';
    } catch {
      return 'Course Instructor';
    }
  });
  const [checkingAuth, setCheckingAuth] = useState(Boolean(token));
  const [accessCode, setAccessCode] = useState('');
  const [nameInput, setNameInput] = useState('');
  const [loggingIn, setLoggingIn] = useState(false);
  const [authError, setAuthError] = useState<string | null>(null);

  const [tab, setTab] = useState<DashboardTab>('mastery');
  const [overview, setOverview] = useState<InstructorOverview | null>(null);
  const [uploadedQuestions, setUploadedQuestions] = useState<Array<Record<string, any>>>([]);
  const [loadingData, setLoadingData] = useState(false);
  const [dataError, setDataError] = useState<string | null>(null);
  const [submissionFilter, setSubmissionFilter] = useState<'all' | 'quiz' | 'code' | 'grade'>('all');

  // Upload question state
  const [qType, setQType] = useState<'mcq' | 'calculation' | 'derivation' | 'coding'>('mcq');
  const [qChapter, setQChapter] = useState<number>(9);
  const [qTopic, setQTopic] = useState<string>('The Transformer');
  const [qDifficulty, setQDifficulty] = useState<'beginner' | 'intermediate' | 'advanced'>('intermediate');
  const [qText, setQText] = useState('');
  const [optA, setOptA] = useState('');
  const [optB, setOptB] = useState('');
  const [optC, setOptC] = useState('');
  const [optD, setOptD] = useState('');
  const [correctAnswer, setCorrectAnswer] = useState<'A' | 'B' | 'C' | 'D'>('A');
  const [qPoints, setQPoints] = useState('1.0');
  const [qExplanation, setQExplanation] = useState('');
  const [qRefAnswer, setQRefAnswer] = useState('');
  const [criteria, setCriteria] = useState<Array<{ name: string; points: string; description: string }>>([
    { name: 'Conceptual Setup', points: '2.0', description: 'Identifies the core NLP mechanism or equations.' },
    { name: 'Derivation / Implementation', points: '2.0', description: 'Completes the steps accurately without errors.' },
  ]);
  const [uploading, setUploading] = useState(false);

  const signOut = useCallback(() => {
    try {
      window.sessionStorage.removeItem(TOKEN_KEY);
      window.sessionStorage.removeItem(NAME_KEY);
    } catch {
      /* ignore */
    }
    setToken(null);
    setOverview(null);
    setUploadedQuestions([]);
    setAuthError(null);
  }, []);

  const loadDashboard = useCallback(
    async (activeToken: string) => {
      setLoadingData(true);
      setDataError(null);
      try {
        const [ov, qList] = await Promise.all([
          getInstructorOverview(activeToken),
          listInstructorQuestions(activeToken),
        ]);
        setOverview(ov);
        setUploadedQuestions(qList.questions || []);
      } catch (err: any) {
        const msg = err?.message || 'Failed to load instructor dashboard.';
        setDataError(msg);
        if (msg.toLowerCase().includes('session') || msg.toLowerCase().includes('auth') || msg.toLowerCase().includes('token')) {
          signOut();
        }
      } finally {
        setLoadingData(false);
      }
    },
    [signOut],
  );

  useEffect(() => {
    if (!token) {
      setCheckingAuth(false);
      return;
    }
    let cancelled = false;
    setCheckingAuth(true);
    verifyInstructorToken(token)
      .then((res) => {
        if (cancelled) return;
        setInstructorName(res.instructor_name || 'Course Instructor');
        void loadDashboard(token);
      })
      .catch(() => {
        if (!cancelled) signOut();
      })
      .finally(() => {
        if (!cancelled) setCheckingAuth(false);
      });
    return () => {
      cancelled = true;
    };
  }, [token, loadDashboard, signOut]);

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!accessCode.trim()) return;
    setLoggingIn(true);
    setAuthError(null);
    try {
      const res = await instructorLogin(accessCode, nameInput);
      try {
        window.sessionStorage.setItem(TOKEN_KEY, res.token);
        window.sessionStorage.setItem(NAME_KEY, res.instructor_name);
      } catch {
        /* ignore */
      }
      setToken(res.token);
      setInstructorName(res.instructor_name);
      setAccessCode('');
      toast.success('Instructor signed in', `Welcome, ${res.instructor_name}`);
    } catch (err: any) {
      setAuthError(err?.message || 'Invalid instructor access code.');
    } finally {
      setLoggingIn(false);
    }
  };

  const handleChapterSelect = (chNum: number) => {
    setQChapter(chNum);
    const meta = CHAPTERS.find((c) => c.number === chNum);
    if (meta) setQTopic(meta.shortTitle);
  };

  const handleUploadQuestion = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!token) return;
    setUploading(true);
    try {
      const isMcqType = qType === 'mcq' || qType === 'calculation';
      const payload: UploadQuestionPayload = {
        question_type: qType,
        topic: qTopic.trim(),
        chapter: qChapter,
        difficulty: qDifficulty,
        question: qText.trim(),
      };

      if (isMcqType) {
        payload.options = { A: optA.trim(), B: optB.trim(), C: optC.trim(), D: optD.trim() };
        payload.correct_answer = correctAnswer;
        payload.points = Math.max(0.5, Number(qPoints) || 1.0);
        payload.explanation = qExplanation.trim();
      } else {
        payload.criteria = criteria
          .filter((c) => c.name.trim())
          .map((c) => ({
            name: c.name.trim(),
            points: Math.max(0.5, Number(c.points) || 1.0),
            description: c.description.trim(),
          }));
        payload.reference_answer = qRefAnswer.trim() || undefined;
      }

      const res = await uploadInstructorQuestion(token, payload);
      toast.success('Question added to bank', `${res.id} saved to ${res.target_file}`);
      setQText('');
      setOptA('');
      setOptB('');
      setOptC('');
      setOptD('');
      setQExplanation('');
      setQRefAnswer('');
      await loadDashboard(token);
    } catch (err: any) {
      toast.error('Upload failed', err?.message || 'Please check the question fields.');
    } finally {
      setUploading(false);
    }
  };

  const filteredSubmissions = useMemo(() => {
    const items = overview?.submissions ?? [];
    if (submissionFilter === 'all') return items;
    return items.filter((s) => s.kind === submissionFilter);
  }, [overview?.submissions, submissionFilter]);

  if (checkingAuth) {
    return (
      <div className="mx-auto flex max-w-md flex-col items-center justify-center px-4 py-20 text-center">
        <RefreshCw className="h-6 w-6 animate-spin text-accent" />
        <p className="mt-3 text-[12px] text-muted">Verifying instructor session…</p>
      </div>
    );
  }

  if (!token) {
    return (
      <div className="mx-auto w-full max-w-[500px] px-4 py-12 sm:px-6">
        <div className="surface-card p-6 sm:p-7">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl border border-accent/30 bg-accent/10 text-accent-soft">
              <ShieldCheck className="h-5 w-5" />
            </div>
            <div>
              <p className="label-caps">Restricted workspace</p>
              <h1 className="text-[20px] font-semibold tracking-tight text-ink">Instructor Sign In</h1>
            </div>
          </div>

          <p className="mt-3 text-[12px] leading-relaxed text-muted">
            Sign in with the instructor access code to view class BKT mastery, review submissions & grades, inspect sandbox intrusion/plagiarism alerts, and publish new questions to the adaptive quiz bank.
          </p>

          {authError && (
            <div className="mt-4 flex items-start gap-2 rounded-lg border border-danger/30 bg-danger/[0.06] px-3 py-2.5 text-[11px] text-danger">
              <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
              <span>{authError}</span>
            </div>
          )}

          <form onSubmit={handleLogin} className="mt-5 space-y-4">
            <div>
              <label htmlFor="inst-name" className="mb-1.5 block text-[11px] font-medium text-muted">
                Instructor name (optional)
              </label>
              <input
                id="inst-name"
                type="text"
                value={nameInput}
                onChange={(e) => setNameInput(e.target.value)}
                placeholder="Prof. ENSIA NLP"
                className="focus-ring h-10 w-full rounded-lg border border-line bg-surface2/50 px-3 text-[12px] text-ink placeholder:text-subtle"
              />
            </div>
            <div>
              <label htmlFor="inst-code" className="mb-1.5 block text-[11px] font-medium text-muted">
                Access code
              </label>
              <div className="relative">
                <KeyRound className="pointer-events-none absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-subtle" />
                <input
                  id="inst-code"
                  type="password"
                  value={accessCode}
                  onChange={(e) => setAccessCode(e.target.value)}
                  placeholder="Enter INSTRUCTOR_ACCESS_CODE"
                  className="focus-ring h-10 w-full rounded-lg border border-line bg-surface2/50 pl-9 pr-3 font-mono text-[12px] text-ink placeholder:text-subtle"
                  required
                />
              </div>
              <p className="mt-1.5 text-[10px] text-subtle">
                Default local code: <code className="text-muted">ensia-nlp-instructor</code> (configurable via{' '}
                <code className="text-muted">INSTRUCTOR_ACCESS_CODE</code>).
              </p>
            </div>

            <div className="flex items-center justify-between gap-3 pt-2">
              <Button type="button" variant="ghost" size="sm" onClick={() => onNavigate('tutor')}>
                Back to student view
              </Button>
              <Button type="submit" variant="primary" loading={loggingIn} leading={<Lock className="h-3.5 w-3.5" />}>
                Sign in
              </Button>
            </div>
          </form>
        </div>
      </div>
    );
  }

  const summary = overview?.summary;
  const safetyCount = (summary?.intrusion_alerts_count ?? 0) + (summary?.plagiarism_flags_count ?? 0);

  return (
    <div className="mx-auto w-full max-w-[1360px] px-4 py-6 sm:px-6 lg:px-8 lg:py-8">
      {/* Header */}
      <div className="mb-6 flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <div className="mb-2 flex items-center gap-2">
            <span className="label-caps">Instructor portal</span>
            <Badge variant="accent">{instructorName}</Badge>
          </div>
          <h1 className="text-[25px] font-semibold tracking-[-0.03em] text-ink">Class Monitoring & Quiz Bank</h1>
          <p className="mt-1.5 max-w-2xl text-[13px] leading-relaxed text-muted">
            Monitor chapter-level BKT mastery across students, audit submissions and safety alerts, and publish verified questions directly into Amani's quiz generator.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <Button
            size="sm"
            variant="outline"
            onClick={() => token && void loadDashboard(token)}
            loading={loadingData}
            leading={<RefreshCw className="h-3.5 w-3.5" />}
          >
            Refresh
          </Button>
          <Button size="sm" variant="ghost" onClick={signOut} leading={<LogOut className="h-3.5 w-3.5" />}>
            Sign out
          </Button>
        </div>
      </div>

      {dataError && (
        <div className="mb-4 flex items-start gap-2.5 rounded-xl border border-danger/25 bg-danger/[0.06] px-4 py-3 text-[11px] text-danger">
          <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" />
          <span>{dataError}</span>
        </div>
      )}

      {/* KPI Row */}
      <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
        <div className="surface-card p-4">
          <div className="flex items-center justify-between">
            <p className="text-[9.5px] uppercase tracking-wider text-subtle">Students tracked</p>
            <Users className="h-3.5 w-3.5 text-subtle" />
          </div>
          <p className="mt-2 font-mono text-xl font-medium text-ink">{summary?.total_students ?? 0}</p>
          <p className="mt-1 text-[9.5px] text-subtle">Active SQLite learner profiles</p>
        </div>
        <div className="surface-card p-4">
          <div className="flex items-center justify-between">
            <p className="text-[9.5px] uppercase tracking-wider text-subtle">Avg class mastery</p>
            <Sparkles className="h-3.5 w-3.5 text-accent-soft" />
          </div>
          <p className="mt-2 font-mono text-xl font-medium text-ink">{summary?.average_mastery_pct ?? 20}%</p>
          <p className="mt-1 text-[9.5px] text-subtle">Across 14 syllabus chapters</p>
        </div>
        <div className="surface-card p-4">
          <div className="flex items-center justify-between">
            <p className="text-[9.5px] uppercase tracking-wider text-subtle">Submissions</p>
            <ClipboardCheck className="h-3.5 w-3.5 text-subtle" />
          </div>
          <p className="mt-2 font-mono text-xl font-medium text-ink">{summary?.total_submissions ?? 0}</p>
          <p className="mt-1 text-[9.5px] text-subtle">
            Bank: {summary?.exercise_bank_count ?? 0} MCQs · {summary?.rubrics_count ?? 0} rubrics
          </p>
        </div>
        <div className="surface-card p-4">
          <div className="flex items-center justify-between">
            <p className="text-[9.5px] uppercase tracking-wider text-subtle">Safety flags</p>
            <ShieldAlert className={cn('h-3.5 w-3.5', safetyCount > 0 ? 'text-danger' : 'text-success')} />
          </div>
          <p className={cn('mt-2 font-mono text-xl font-medium', safetyCount > 0 ? 'text-danger' : 'text-success')}>
            {safetyCount}
          </p>
          <p className="mt-1 text-[9.5px] text-subtle">
            {summary?.intrusion_alerts_count ?? 0} intrusion · {summary?.plagiarism_flags_count ?? 0} plagiarism
          </p>
        </div>
      </div>

      {/* Dashboard Tabs */}
      <div className="mt-5 flex flex-wrap gap-1.5 border-b border-line pb-3">
        {(
          [
            { id: 'mastery', label: 'Class mastery', icon: BookOpen },
            { id: 'submissions', label: 'Submissions & grades', icon: Award },
            { id: 'safety', label: `Safety & alerts${safetyCount ? ` (${safetyCount})` : ''}`, icon: ShieldAlert },
            { id: 'upload', label: 'Upload question', icon: FilePlus2 },
          ] as const
        ).map((item) => {
          const Icon = item.icon;
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => setTab(item.id)}
              className={cn(
                'focus-ring flex items-center gap-1.5 rounded-lg border px-3 py-1.5 text-[11.5px] font-medium transition-colors',
                tab === item.id
                  ? 'border-accent/40 bg-accent/[0.12] text-ink'
                  : 'border-line bg-surface text-muted hover:border-line-strong hover:text-ink',
              )}
            >
              <Icon className="h-3.5 w-3.5" />
              {item.label}
            </button>
          );
        })}
      </div>

      {/* Tab 1: Class Mastery & Student Roster */}
      {tab === 'mastery' && (
        <div className="mt-5 space-y-5">
          <section className="surface-card p-5">
            <div className="mb-4 flex items-center justify-between">
              <div>
                <p className="label-caps mb-1">Curriculum heatmap</p>
                <h2 className="text-[14px] font-semibold text-ink">Class mastery per chapter</h2>
              </div>
              <Badge variant="outline">{overview?.chapter_mastery.length ?? 0} chapters</Badge>
            </div>
            <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
              {(overview?.chapter_mastery ?? []).map((ch) => (
                <div key={ch.chapter} className="rounded-xl border border-line bg-surface2/35 p-3.5">
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-mono text-[10px] text-subtle">Ch {String(ch.chapter).padStart(2, '0')}</span>
                    {ch.struggling_students > 0 ? (
                      <Badge variant="warning">{ch.struggling_students} struggling</Badge>
                    ) : (
                      <Badge variant="neutral">{ch.students_practised} active</Badge>
                    )}
                  </div>
                  <p className="mt-1.5 truncate text-[11.5px] font-medium text-ink">{ch.topic}</p>
                  <div className="mt-2.5 flex items-center gap-2">
                    <ProgressBar
                      value={ch.avg_mastery_pct}
                      size="xs"
                      barClassName={
                        ch.avg_mastery_pct >= 75 ? 'bg-success' : ch.avg_mastery_pct >= 50 ? 'bg-accent' : 'bg-warning'
                      }
                      className="flex-1"
                    />
                    <span className="font-mono text-[10.5px] text-ink">{ch.avg_mastery_pct}%</span>
                  </div>
                  <p className="mt-1.5 text-[9.5px] text-subtle">
                    {ch.total_attempts} attempts
                    {ch.accuracy_pct != null ? ` · ${ch.accuracy_pct}% accuracy` : ''}
                  </p>
                </div>
              ))}
            </div>
          </section>

          <section className="surface-card p-5">
            <div className="mb-4 flex items-center justify-between">
              <div>
                <p className="label-caps mb-1">Cohort</p>
                <h2 className="text-[14px] font-semibold text-ink">Student mastery roster</h2>
              </div>
              <span className="font-mono text-[10px] text-subtle">{overview?.students.length ?? 0} students</span>
            </div>
            {!overview?.students.length ? (
              <EmptyState
                bare
                compact
                icon={<Users className="h-4 w-4" />}
                title="No student activity recorded yet"
                description="Once students answer quizzes, submit code, or evaluate written answers, their profiles appear here."
              />
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full text-left text-[11.5px]">
                  <thead>
                    <tr className="border-b border-line text-[10px] uppercase tracking-wider text-subtle">
                      <th className="pb-2.5 pr-4">Student ID</th>
                      <th className="pb-2.5 pr-4">Overall mastery</th>
                      <th className="pb-2.5 pr-4">Chapters mastered</th>
                      <th className="pb-2.5 pr-4">Quizzes / Code / Grades</th>
                      <th className="pb-2.5">Last active</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-line/60">
                    {overview.students.map((s) => (
                      <tr key={s.student_id} className="hover:bg-white/[0.02]">
                        <td className="py-2.5 pr-4 font-mono font-medium text-ink">{s.student_id}</td>
                        <td className="py-2.5 pr-4">
                          <div className="flex items-center gap-2">
                            <ProgressBar value={s.overall_mastery_pct} size="xs" className="w-24" />
                            <span className="font-mono text-[11px] text-muted">{s.overall_mastery_pct}%</span>
                          </div>
                        </td>
                        <td className="py-2.5 pr-4 font-mono text-muted">{s.chapters_mastered} / 14</td>
                        <td className="py-2.5 pr-4 font-mono text-subtle">
                          {s.quizzes_taken} / {s.code_runs} / {s.gradings}
                        </td>
                        <td className="py-2.5 font-mono text-[10px] text-subtle">
                          {s.last_active ? formatRelativeTime(s.last_active) : '—'}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>
        </div>
      )}

      {/* Tab 2: Submissions & Grades */}
      {tab === 'submissions' && (
        <section className="surface-card mt-5 p-5">
          <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
            <div>
              <p className="label-caps mb-1">Audit log</p>
              <h2 className="text-[14px] font-semibold text-ink">Recent submissions & grades</h2>
            </div>
            <div className="flex gap-1">
              {(['all', 'quiz', 'code', 'grade'] as const).map((kind) => (
                <button
                  key={kind}
                  type="button"
                  onClick={() => setSubmissionFilter(kind)}
                  className={cn(
                    'rounded-md border px-2.5 py-1 text-[10.5px] capitalize transition-colors',
                    submissionFilter === kind
                      ? 'border-accent/40 bg-accent/15 text-ink'
                      : 'border-line bg-surface text-subtle hover:text-muted',
                  )}
                >
                  {kind}
                </button>
              ))}
            </div>
          </div>

          {filteredSubmissions.length === 0 ? (
            <EmptyState
              bare
              compact
              icon={<ClipboardCheck className="h-4 w-4" />}
              title="No matching submissions"
              description="Student quiz answers, sandbox code runs, and rubric evaluations will appear here."
            />
          ) : (
            <div className="space-y-2">
              {filteredSubmissions.map((sub) => (
                <div
                  key={sub.id}
                  className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-line bg-surface2/30 px-3.5 py-2.5"
                >
                  <div className="flex min-w-0 items-center gap-3">
                    <span
                      className={cn(
                        'flex h-7 w-7 shrink-0 items-center justify-center rounded-lg border',
                        sub.is_success
                          ? 'border-success/30 bg-success/10 text-success'
                          : 'border-danger/30 bg-danger/10 text-danger',
                      )}
                    >
                      {sub.kind === 'code' ? (
                        <Code2 className="h-3.5 w-3.5" />
                      ) : sub.kind === 'grade' ? (
                        <Award className="h-3.5 w-3.5" />
                      ) : sub.is_success ? (
                        <CheckCircle2 className="h-3.5 w-3.5" />
                      ) : (
                        <XCircle className="h-3.5 w-3.5" />
                      )}
                    </span>
                    <div className="min-w-0">
                      <p className="truncate text-[11.5px] font-medium text-ink">
                        <span className="font-mono text-cyan">{sub.student_id}</span> · {sub.topic}
                      </p>
                      <p className="mt-0.5 text-[10px] text-subtle">
                        <span className="uppercase">{sub.kind}</span>
                        {sub.chapter ? ` · Ch ${sub.chapter}` : ''}
                        {sub.error_type ? ` · ${sub.error_type}` : ''}
                      </p>
                    </div>
                  </div>
                  <div className="flex items-center gap-3">
                    {sub.score != null && sub.max_score != null && (
                      <Badge variant={sub.is_success ? 'success' : 'danger'} className="font-mono">
                        {sub.score}/{sub.max_score}
                      </Badge>
                    )}
                    <span className="font-mono text-[10px] text-subtle">{formatRelativeTime(sub.timestamp)}</span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>
      )}

      {/* Tab 3: Safety & Alerts */}
      {tab === 'safety' && (
        <div className="mt-5 grid grid-cols-1 gap-4 lg:grid-cols-2">
          <section className="surface-card p-5">
            <div className="mb-4 flex items-center justify-between">
              <div>
                <p className="label-caps mb-1">Sandbox security</p>
                <h2 className="text-[14px] font-semibold text-ink">Intrusion alerts</h2>
              </div>
              <Badge variant={overview?.intrusion_alerts.length ? 'danger' : 'success'}>
                {overview?.intrusion_alerts.length ?? 0} alerts
              </Badge>
            </div>
            {!overview?.intrusion_alerts.length ? (
              <EmptyState
                bare
                compact
                icon={<ShieldCheck className="h-4 w-4 text-success" />}
                title="No intrusion attempts"
                description="Forbidden imports, file/network calls, and repeat offenders flagged by the sandbox will appear here."
              />
            ) : (
              <div className="space-y-2.5">
                {overview.intrusion_alerts.map((alert) => (
                  <div key={alert.id} className="rounded-xl border border-danger/30 bg-danger/[0.05] p-3.5">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono text-[11px] font-semibold text-ink">
                        {alert.student_id} · {alert.task_id}
                      </span>
                      <div className="flex items-center gap-1.5">
                        {alert.rate_limited && <Badge variant="danger">rate-limited</Badge>}
                        <Badge variant="warning">{alert.error_type}</Badge>
                      </div>
                    </div>
                    <p className="mt-1.5 text-[11px] text-muted">{alert.violation}</p>
                    <p className="mt-1 font-mono text-[9.5px] text-subtle">
                      {formatRelativeTime(alert.timestamp)} · source: {alert.source}
                    </p>
                  </div>
                ))}
              </div>
            )}
          </section>

          <section className="surface-card p-5">
            <div className="mb-4 flex items-center justify-between">
              <div>
                <p className="label-caps mb-1">Academic integrity</p>
                <h2 className="text-[14px] font-semibold text-ink">Anti-plagiarism flags</h2>
              </div>
              <Badge variant={overview?.plagiarism_flags.length ? 'warning' : 'success'}>
                {overview?.plagiarism_flags.length ?? 0} flagged
              </Badge>
            </div>
            {!overview?.plagiarism_flags.length ? (
              <EmptyState
                bare
                compact
                icon={<ShieldCheck className="h-4 w-4 text-success" />}
                title="No plagiarism flags"
                description="High-similarity code or open-answer submissions detected across students will surface here."
              />
            ) : (
              <div className="space-y-2.5">
                {overview.plagiarism_flags.map((flag) => (
                  <div key={flag.id} className="rounded-xl border border-warning/30 bg-warning/[0.05] p-3.5">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono text-[11px] font-semibold text-ink">
                        {flag.student_id} ↔ {flag.matched_student_id}
                      </span>
                      <Badge variant="warning">{Math.round(flag.similarity_score * 100)}% similar</Badge>
                    </div>
                    <p className="mt-1.5 text-[11px] text-muted">Assignment: {flag.task_or_problem}</p>
                    <p className="mt-1 font-mono text-[9.5px] text-subtle">
                      {formatRelativeTime(flag.timestamp)} · source: {flag.source}
                    </p>
                  </div>
                ))}
              </div>
            )}
          </section>
        </div>
      )}

      {/* Tab 4: Upload Question to Quiz Bank */}
      {tab === 'upload' && (
        <div className="mt-5 grid grid-cols-1 gap-4 xl:grid-cols-12">
          <form onSubmit={handleUploadQuestion} className="surface-card space-y-4 p-5 xl:col-span-7">
            <div className="flex items-center justify-between border-b border-line pb-3">
              <div>
                <p className="label-caps mb-1">Quiz bank publisher</p>
                <h2 className="text-[14px] font-semibold text-ink">Add question to adaptive bank</h2>
              </div>
              <Badge variant="cyan">
                {qType === 'mcq' || qType === 'calculation' ? 'exercise_bank.jsonl' : 'grading_rubrics.jsonl'}
              </Badge>
            </div>

            <div className="grid gap-3 sm:grid-cols-3">
              <div>
                <label className="mb-1 block text-[11px] font-medium text-muted">Format</label>
                <select
                  value={qType}
                  onChange={(e) => setQType(e.target.value as any)}
                  className="focus-ring h-9 w-full rounded-lg border border-line bg-surface2/50 px-2.5 text-[11.5px] text-ink"
                >
                  <option value="mcq">Multiple choice (MCQ)</option>
                  <option value="calculation">Calculation (MCQ)</option>
                  <option value="derivation">Open derivation (Rubric)</option>
                  <option value="coding">Open coding (Rubric)</option>
                </select>
              </div>
              <div>
                <label className="mb-1 block text-[11px] font-medium text-muted">Chapter</label>
                <select
                  value={qChapter}
                  onChange={(e) => handleChapterSelect(Number(e.target.value))}
                  className="focus-ring h-9 w-full rounded-lg border border-line bg-surface2/50 px-2.5 text-[11.5px] text-ink"
                >
                  {CHAPTERS.filter((c) => c.number != null).map((c) => (
                    <option key={c.slug} value={c.number!}>
                      Ch {String(c.number).padStart(2, '0')} · {c.shortTitle}
                    </option>
                  ))}
                </select>
              </div>
              <div>
                <label className="mb-1 block text-[11px] font-medium text-muted">Difficulty</label>
                <select
                  value={qDifficulty}
                  onChange={(e) => setQDifficulty(e.target.value as any)}
                  className="focus-ring h-9 w-full rounded-lg border border-line bg-surface2/50 px-2.5 text-[11.5px] text-ink"
                >
                  <option value="beginner">Beginner</option>
                  <option value="intermediate">Intermediate</option>
                  <option value="advanced">Advanced</option>
                </select>
              </div>
            </div>

            <div>
              <label className="mb-1 block text-[11px] font-medium text-muted">Topic label</label>
              <input
                type="text"
                value={qTopic}
                onChange={(e) => setQTopic(e.target.value)}
                required
                className="focus-ring h-9 w-full rounded-lg border border-line bg-surface2/50 px-3 text-[12px] text-ink"
              />
            </div>

            <div>
              <div className="mb-1 flex items-center justify-between">
                <label className="text-[11px] font-medium text-muted">Question prompt (supports LaTeX `$...$`)</label>
                {(qType === 'derivation' || qType === 'coding') && (
                  <span className={cn('font-mono text-[10px]', qText.trim().length >= 80 ? 'text-success' : 'text-warning')}>
                    {qText.trim().length}/80 chars min
                  </span>
                )}
              </div>
              <textarea
                rows={4}
                value={qText}
                onChange={(e) => setQText(e.target.value)}
                required
                placeholder="Write the question or problem statement…"
                className="focus-ring w-full rounded-lg border border-line bg-[#0b0b0f] p-3 text-[12px] text-ink placeholder:text-subtle"
              />
            </div>

            {qType === 'mcq' || qType === 'calculation' ? (
              <>
                <div className="grid gap-2.5 sm:grid-cols-2">
                  {(
                    [
                      ['A', optA, setOptA],
                      ['B', optB, setOptB],
                      ['C', optC, setOptC],
                      ['D', optD, setOptD],
                    ] as const
                  ).map(([letter, val, setter]) => (
                    <div key={letter}>
                      <label className="mb-1 block font-mono text-[10px] text-subtle">Option {letter}</label>
                      <input
                        type="text"
                        value={val}
                        onChange={(e) => setter(e.target.value)}
                        required
                        placeholder={`Choice ${letter}`}
                        className="focus-ring h-9 w-full rounded-lg border border-line bg-surface2/50 px-3 text-[11.5px] text-ink"
                      />
                    </div>
                  ))}
                </div>

                <div className="grid gap-3 sm:grid-cols-2">
                  <div>
                    <label className="mb-1 block text-[11px] font-medium text-muted">Correct option</label>
                    <select
                      value={correctAnswer}
                      onChange={(e) => setCorrectAnswer(e.target.value as any)}
                      className="focus-ring h-9 w-full rounded-lg border border-line bg-surface2/50 px-2.5 text-[11.5px] text-ink"
                    >
                      <option value="A">A</option>
                      <option value="B">B</option>
                      <option value="C">C</option>
                      <option value="D">D</option>
                    </select>
                  </div>
                  <div>
                    <label className="mb-1 block text-[11px] font-medium text-muted">Points</label>
                    <input
                      type="number"
                      step="0.5"
                      min="0.5"
                      value={qPoints}
                      onChange={(e) => setQPoints(e.target.value)}
                      className="focus-ring h-9 w-full rounded-lg border border-line bg-surface2/50 px-3 font-mono text-[11.5px] text-ink"
                    />
                  </div>
                </div>

                <div>
                  <label className="mb-1 block text-[11px] font-medium text-muted">Explanation</label>
                  <textarea
                    rows={2}
                    value={qExplanation}
                    onChange={(e) => setQExplanation(e.target.value)}
                    placeholder="Why is the correct option right?"
                    className="focus-ring w-full rounded-lg border border-line bg-[#0b0b0f] p-3 text-[11.5px] text-ink placeholder:text-subtle"
                  />
                </div>
              </>
            ) : (
              <>
                <div>
                  <div className="mb-2 flex items-center justify-between">
                    <label className="text-[11px] font-medium text-muted">Marking rubric criteria</label>
                    <Button
                      type="button"
                      size="xs"
                      variant="outline"
                      onClick={() => setCriteria((prev) => [...prev, { name: '', points: '1.0', description: '' }])}
                      leading={<Plus className="h-3 w-3" />}
                    >
                      Add criterion
                    </Button>
                  </div>
                  <div className="space-y-2">
                    {criteria.map((c, idx) => (
                      <div key={idx} className="grid grid-cols-12 gap-2 rounded-lg border border-line bg-surface2/30 p-2">
                        <input
                          type="text"
                          value={c.name}
                          onChange={(e) =>
                            setCriteria((prev) => prev.map((row, i) => (i === idx ? { ...row, name: e.target.value } : row)))
                          }
                          placeholder="Criterion title"
                          className="col-span-5 rounded border border-line bg-surface px-2 py-1 text-[11px] text-ink"
                        />
                        <input
                          type="number"
                          step="0.5"
                          min="0.5"
                          value={c.points}
                          onChange={(e) =>
                            setCriteria((prev) => prev.map((row, i) => (i === idx ? { ...row, points: e.target.value } : row)))
                          }
                          className="col-span-2 rounded border border-line bg-surface px-2 py-1 font-mono text-[11px] text-ink"
                        />
                        <input
                          type="text"
                          value={c.description}
                          onChange={(e) =>
                            setCriteria((prev) =>
                              prev.map((row, i) => (i === idx ? { ...row, description: e.target.value } : row)),
                            )
                          }
                          placeholder="What earns full marks"
                          className="col-span-4 rounded border border-line bg-surface px-2 py-1 text-[11px] text-ink"
                        />
                        <button
                          type="button"
                          disabled={criteria.length <= 1}
                          onClick={() => setCriteria((prev) => prev.filter((_, i) => i !== idx))}
                          className="col-span-1 flex items-center justify-center text-subtle hover:text-danger disabled:opacity-30"
                          aria-label="Remove criterion"
                        >
                          <Trash2 className="h-3.5 w-3.5" />
                        </button>
                      </div>
                    ))}
                  </div>
                </div>

                <div>
                  <label className="mb-1 block text-[11px] font-medium text-muted">Reference solution (optional)</label>
                  <textarea
                    rows={3}
                    value={qRefAnswer}
                    onChange={(e) => setQRefAnswer(e.target.value)}
                    placeholder="Worked reference answer shown after self-assessment…"
                    className="focus-ring w-full rounded-lg border border-line bg-[#0b0b0f] p-3 text-[11.5px] text-ink placeholder:text-subtle"
                  />
                </div>
              </>
            )}

            <div className="flex items-center justify-end border-t border-line pt-3">
              <Button type="submit" variant="primary" loading={uploading} leading={<FilePlus2 className="h-3.5 w-3.5" />}>
                Publish to quiz bank
              </Button>
            </div>
          </form>

          <section className="surface-card p-5 xl:col-span-5">
            <div className="mb-4 flex items-center justify-between">
              <div>
                <p className="label-caps mb-1">Published</p>
                <h2 className="text-[14px] font-semibold text-ink">Instructor-authored items</h2>
              </div>
              <Badge variant="neutral">{uploadedQuestions.length}</Badge>
            </div>
            {uploadedQuestions.length === 0 ? (
              <EmptyState
                bare
                compact
                icon={<Database className="h-4 w-4" />}
                title="No instructor uploads yet"
                description="Questions you publish on the left are appended directly to the quiz bank and become immediately available in Practice Lab."
              />
            ) : (
              <div className="max-h-[540px] space-y-2.5 overflow-y-auto pr-1">
                {uploadedQuestions.map((q) => (
                  <div key={q.id} className="rounded-xl border border-line bg-surface2/35 p-3">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono text-[10px] text-accent-soft">{q.id}</span>
                      <div className="flex items-center gap-1.5">
                        {q.difficulty && <Badge variant="neutral">{q.difficulty}</Badge>}
                        <Badge variant="outline">{q.type || q.target}</Badge>
                      </div>
                    </div>
                    <p className="mt-1.5 line-clamp-3 text-[11.5px] text-ink">{q.question || q.exercise}</p>
                    <p className="mt-1 text-[10px] text-subtle">
                      {q.topic}
                      {q.chapter ? ` · Ch ${q.chapter}` : ''}
                    </p>
                  </div>
                ))}
              </div>
            )}
          </section>
        </div>
      )}
    </div>
  );
};
