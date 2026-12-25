export type Route =
  | 'tutor'
  | 'library'
  | 'quiz'
  | 'sandbox'
  | 'grader'
  | 'analytics'
  | 'knowledge'
  | 'bookmarks'
  | 'settings'
  | 'instructor';

/** @deprecated kept for compatibility with earlier view wiring */
export type ActiveTab = Route;

export interface CitationItem {
  citation: string;
  document: string;
  slide_num: number | null;
  relevance_score: number;
  excerpt: string;
}

export type MessageStatus = 'streaming' | 'done' | 'error';

export interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  citations?: CitationItem[];
  timestamp: string;
  status?: MessageStatus;
}

export interface QuizQuestion {
  topic: string;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
  question: string;
  options?: Record<string, string> | null;
  solution: string;
  marking_rubric?: Array<{ criterion: string; points: number }>;
  total_points?: number;
  explanation: string;
}

export interface QuizResponse {
  id?: string;
  chapter?: number | null;
  chapter_title?: string | null;
  topic: string;
  difficulty: string;
  requested_difficulty?: string;
  question_type: string;
  type?: string;
  source?: string;
  verified?: boolean;
  question?: string;
  options?: Record<string, string> | null;
  correct_answer?: string | null;
  points?: number;
  explanation?: string;
  exercise: QuizQuestion;
  grounding_sources?: string[];
  adaptive_selection?: {
    active: boolean;
    reason: string;
    target_chapter?: number | null;
    target_difficulty?: string;
  };
}

export interface MasteryUpdate {
  tracked?: boolean;
  chapter?: number | null;
  topic?: string | null;
  difficulty?: string;
  credit?: number;
  prior_mastery?: number | null;
  new_mastery?: number | null;
  delta?: number;
  mastered?: boolean;
  reason?: string;
}

export interface PracticeRecommendationBrief {
  chapter: number;
  topic: string;
  mastery: number;
}

export interface PracticeRecommendation {
  topic: string;
  chapter: number;
  recommended_difficulty: 'beginner' | 'intermediate' | 'advanced';
  mastery?: number;
  reason: string;
  prerequisites?: PracticeRecommendationBrief[];
  alternatives?: PracticeRecommendationBrief[];
}

export interface QuizSubmitResponse {
  is_correct: boolean;
  awarded_points: number;
  max_points: number;
  mastery_update: MasteryUpdate;
  next_recommendation: PracticeRecommendation;
}

export type ChapterMasteryStatus = 'mastered' | 'in_progress' | 'ready' | 'locked';

export interface ChapterMasteryItem {
  chapter: number;
  topic: string;
  mastery: number;
  mastery_pct: number;
  attempts: number;
  correct: number;
  status: ChapterMasteryStatus;
  prerequisites: number[];
}

export interface LearnerProfile {
  student_id: string;
  overall_mastery: number;
  overall_mastery_pct: number;
  chapters_total?: number;
  chapters_mastered?: number;
  chapters_practised?: number;
  mastery_by_topic: Record<string, number>;
  chapter_breakdown?: ChapterMasteryItem[];
  strengths?: PracticeRecommendationBrief[];
  focus_areas?: PracticeRecommendationBrief[];
  activity_counts?: {
    quizzes_taken: number;
    code_runs: number;
    gradings: number;
    tutor_questions: number;
  };
  recommendation: string;
  next_practice?: PracticeRecommendation;
}

export interface BackendLearningEvent {
  id: string;
  kind: string;
  chapter: number | null;
  details: Record<string, any>;
  timestamp: number;
}

export interface RubricCriterion {
  criterion: string;
  points_awarded: number;
  max_points: number;
  status: 'passed' | 'partial' | 'failed';
  comment: string;
}

export interface EvaluationResult {
  earned_score: number;
  total_score: number;
  criteria_breakdown: RubricCriterion[];
  strengths: string[];
  weaknesses: string[];
  actionable_feedback: string;
}

export interface CodingTask {
  id: string;
  title: string;
  chapter: string;
  difficulty: string;
  starter_code: string;
  description: string;
}

export interface ExecutionTestDetail {
  name: string;
  status: 'PASSED' | 'FAILED' | 'ERROR' | string;
  message?: string;
  line?: number | null;
}

export interface ExecutionResult {
  success: boolean;
  passed: number;
  total: number;
  returncode: number | null;
  elapsed_seconds: number;
  output: string;
  has_error: boolean;
  error_type?: string | null;
  error_line?: number | null;
  details?: ExecutionTestDetail[];
}

export interface SandboxResponse {
  execution: ExecutionResult;
  ai_diagnosis?: string | null;
  mastery_update?: MasteryUpdate | null;
  /** Intrusion-detection verdict for this submission (null when clean analysis unavailable). */
  intrusion?: IntrusionResult | null;
}

export interface IntrusionResult {
  flagged: boolean;
  severity: 'critical' | 'high' | 'medium' | 'low' | 'none';
  categories: string[];
  violations: { line: number | null; kind: string; target: string; category: string; severity: string; message: string }[];
  offense_count_total: number;
  offense_count_window: number;
  rate_limited: boolean;
  blocked: boolean;
  message: string;
}

export interface KnowledgeChunk {
  id: string;
  document: string;
  chapter: number | null;
  slide_num: number | null;
  category: string;
  text: string;
  similarity_score: number;
  citation: string;
}

export interface KnowledgeStats {
  total_chunks: number;
  embed_model: string;
  vector_dimension: number;
  metric?: string;
}

export type ActivityKind = 'tutor' | 'quiz' | 'code' | 'grade' | 'search' | 'library' | 'bookmark';

export interface LearningEvent {
  id: string;
  kind: ActivityKind;
  title: string;
  detail?: string;
  timestamp: number;
  chapter?: number | null;
}

export interface QuizAttempt {
  id: string;
  topic: string;
  difficulty: string;
  format: string;
  correct: boolean;
  /** Fractional credit, used for self-assessed non-MCQ answers. */
  score?: number;
  /** Self-reported outcome for non-MCQ formats. */
  selfReported?: boolean;
  timestamp: number;
}

export interface CodeAttempt {
  id: string;
  taskId: string;
  taskTitle: string;
  passed: number;
  total: number;
  success: boolean;
  timestamp: number;
}

export interface GradeAttempt {
  id: string;
  title: string;
  earned: number;
  total: number;
  timestamp: number;
}

export type BookmarkType = 'chapter' | 'slide';

export interface LearningBookmark {
  id: string;
  type: BookmarkType;
  title: string;
  subtitle?: string;
  chapter?: number | null;
  content?: string;
  citation?: string;
  timestamp: number;
}

export interface LearningSnapshot {
  events: LearningEvent[];
  quizAttempts: QuizAttempt[];
  codeAttempts: CodeAttempt[];
  gradeAttempts: GradeAttempt[];
  bookmarks: LearningBookmark[];
  exploredChapters: number[];
  lastChapter: number | null;
  lastVisit: number | null;
}

export interface InstructorChapterMastery {
  chapter: number;
  topic: string;
  avg_mastery: number;
  avg_mastery_pct: number;
  students_practised: number;
  total_attempts: number;
  accuracy_pct: number | null;
  struggling_students: number;
}

export interface InstructorStudentSummary {
  student_id: string;
  display_name: string;
  overall_mastery_pct: number;
  chapters_mastered: number;
  chapters_practised: number;
  total_attempts: number;
  quizzes_taken: number;
  code_runs: number;
  gradings: number;
  last_active: number | null;
}

export interface InstructorSubmission {
  id: string;
  student_id: string;
  kind: 'quiz' | 'code' | 'grade' | string;
  chapter: number | null;
  topic: string;
  score: number | null;
  max_score: number | null;
  is_success: boolean;
  error_type?: string | null;
  timestamp: number;
  details: Record<string, any>;
}

export interface IntrusionAlert {
  id: string;
  student_id: string;
  task_id: string;
  error_type: string;
  violation: string;
  rate_limited: boolean;
  timestamp: number;
  source: string;
}

export interface PlagiarismFlag {
  id: string;
  student_id: string;
  matched_student_id: string;
  task_or_problem: string;
  similarity_score: number;
  timestamp: number;
  source: string;
}

export interface InstructorOverview {
  summary: {
    total_students: number;
    average_mastery_pct: number;
    total_submissions: number;
    intrusion_alerts_count: number;
    plagiarism_flags_count: number;
    exercise_bank_count: number;
    rubrics_count: number;
    instructor_questions_count: number;
  };
  chapter_mastery: InstructorChapterMastery[];
  students: InstructorStudentSummary[];
  submissions: InstructorSubmission[];
  intrusion_alerts: IntrusionAlert[];
  plagiarism_flags: PlagiarismFlag[];
}

export interface UploadQuestionPayload {
  question_type: 'mcq' | 'calculation' | 'derivation' | 'coding';
  topic: string;
  chapter?: number | null;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
  question: string;
  options?: Record<string, string>;
  correct_answer?: string;
  points?: number;
  explanation?: string;
  criteria?: Array<{ name: string; points: number; description?: string }>;
  reference_answer?: string;
}
