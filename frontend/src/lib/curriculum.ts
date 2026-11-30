export type ChapterStage = 'Foundations' | 'Statistical NLP' | 'Neural NLP' | 'Transformers & LLMs' | 'Applications' | 'Parsing' | 'Appendix';

export interface Chapter {
  number: number | null;
  slug: string;
  title: string;
  shortTitle: string;
  document: string;
  stage: ChapterStage;
  chunks: number;
  slides: number;
  summary: string;
  topics: string[];
  objectives: string[];
  practiceTopic: string;
  labTaskId?: string;
}

export const CHAPTERS: Chapter[] = [
  {
    number: 1,
    slug: 'ch-01',
    title: 'Introduction to Natural Language Processing',
    shortTitle: 'Introduction to NLP',
    document: 'Chapter 01_Introduction TALN',
    stage: 'Foundations',
    chunks: 52,
    slides: 55,
    summary: 'The scope of NLP, the anatomy of language, sources of ambiguity, and the classical processing pipeline that the rest of the course builds on.',
    topics: ['What is NLP?', 'Levels of linguistic analysis', 'Ambiguity in language', 'NLP applications', 'Course roadmap'],
    objectives: [
      'Distinguish lexical, syntactic, semantic and pragmatic levels of analysis.',
      'Identify sources of ambiguity and why they matter for modelling.',
      'Map the major NLP task families to their real-world applications.',
    ],
    practiceTopic: 'Introduction to NLP and Language Structure',
  },
  {
    number: 2,
    slug: 'ch-02',
    title: 'Regular Expressions, Tokenization & Edit Distance',
    shortTitle: 'Tokenization & Edit Distance',
    document: 'Chapter 02_Regular Expressions, Tokenization, Edit Distance',
    stage: 'Foundations',
    chunks: 89,
    slides: 90,
    summary: 'Text normalisation, word and subword tokenisation, regular expressions, and dynamic-programming approaches to string comparison.',
    topics: ['Regular expressions', 'Corpora & normalisation', 'Word tokenisation', 'Byte-Pair Encoding', 'Minimum edit distance', 'Dynamic programming'],
    objectives: [
      'Build and reason about regular expressions for text patterns.',
      'Explain why tokenisation is a modelling decision, not a preprocessing detail.',
      'Trace the minimum edit distance dynamic program and implement BPE merges.',
    ],
    practiceTopic: 'Byte-Pair Encoding (BPE) & Edit Distance',
    labTaskId: 'task_01_bpe',
  },
  {
    number: 3,
    slug: 'ch-03',
    title: 'Language Modeling',
    shortTitle: 'Language Modeling',
    document: 'Chapter 03_Language Modeling',
    stage: 'Statistical NLP',
    chunks: 75,
    slides: 75,
    summary: 'N-gram language models, the chain rule, perplexity, and the smoothing techniques required to generalise beyond the training corpus.',
    topics: ['N-gram models', 'Chain rule & probabilities', 'Perplexity', 'Laplace smoothing', 'Interpolation & backoff', 'Text generation'],
    objectives: [
      'Derive the n-gram approximation from the chain rule.',
      'Compute and interpret perplexity and its relationship to cross-entropy.',
      'Select and justify smoothing strategies for sparse count data.',
    ],
    practiceTopic: 'Language Modeling and Perplexity',
    labTaskId: 'task_03_perplexity',
  },
  {
    number: 4,
    slug: 'ch-04',
    title: 'Naive Bayes, Text Classification & Sentiment Analysis',
    shortTitle: 'Naive Bayes & Classification',
    document: 'Chapter 04_Naive Bayes -Text Classification - SA',
    stage: 'Statistical NLP',
    chunks: 72,
    slides: 74,
    summary: 'Probabilistic text classification with the naive Bayes assumption, multinomial estimation, smoothing, and evaluation of sentiment classifiers.',
    topics: ['Text classification', 'Bayes decision rule', 'Naive Bayes assumption', 'Laplace smoothing', 'Sentiment analysis', 'Precision, recall & F1'],
    objectives: [
      'Derive the naive Bayes decision rule for document classification.',
      'Explain the zero-frequency problem and apply add-one smoothing.',
      'Evaluate a classifier with precision, recall, F1 and a confusion matrix.',
    ],
    practiceTopic: 'Naive Bayes with Laplace Smoothing',
  },
  {
    number: 5,
    slug: 'ch-05',
    title: 'Logistic Regression',
    shortTitle: 'Logistic Regression',
    document: 'Chapter 05_Logistic Regression',
    stage: 'Statistical NLP',
    chunks: 75,
    slides: 78,
    summary: 'Discriminative classification, the logistic function, maximum likelihood, gradient-based optimisation, and regularisation for text features.',
    topics: ['Generative vs discriminative models', 'The logistic function', 'Cross-entropy loss', 'Gradient descent', 'Regularisation', 'Multiclass classification'],
    objectives: [
      'Contrast generative and discriminative classifiers on the same task.',
      'Derive the gradient of the logistic loss with respect to weights.',
      'Apply L1/L2 regularisation and explain its effect on text features.',
    ],
    practiceTopic: 'Logistic Regression and Gradient Descent',
  },
  {
    number: 6,
    slug: 'ch-06',
    title: 'Vector Semantics & Embeddings',
    shortTitle: 'Vector Semantics',
    document: 'Chapter 06_Vector Semantics and Embeddings',
    stage: 'Statistical NLP',
    chunks: 97,
    slides: 103,
    summary: 'Distributional meaning, sparse vector representations, word2vec and GloVe, cosine similarity, and the limitations of static embeddings.',
    topics: ['Lexical semantics', 'Term-document matrices', 'PMI & PPMI', 'Word2vec', 'GloVe', 'Cosine similarity', 'Bias in embeddings'],
    objectives: [
      'Explain the distributional hypothesis and its operational consequences.',
      'Compare count-based and prediction-based embedding methods.',
      'Use cosine similarity to reason about semantic neighbourhoods.',
    ],
    practiceTopic: 'Vector Semantics and Cosine Similarity',
  },
  {
    number: 7,
    slug: 'ch-07',
    title: 'Neural Networks & Neural Language Models',
    shortTitle: 'Neural Networks',
    document: 'Chapter 07_Neural Networks',
    stage: 'Neural NLP',
    chunks: 84,
    slides: 86,
    summary: 'Feed-forward networks, backpropagation, learned embeddings, and the transition from count-based to neural language modelling.',
    topics: ['Perceptrons & units', 'Feed-forward networks', 'Backpropagation', 'Learned embeddings', 'Neural language models', 'Dropout & regularisation'],
    objectives: [
      'Compute a forward pass through a small feed-forward network.',
      'Explain how backpropagation assigns credit across layers.',
      'Describe why learned embeddings improve generalisation.',
    ],
    practiceTopic: 'Neural Networks and Backpropagation',
  },
  {
    number: 8,
    slug: 'ch-08',
    title: 'Recurrent Neural Networks & LSTMs',
    shortTitle: 'RNNs & LSTMs',
    document: 'Chapter 08_RNNs-LSTMs',
    stage: 'Neural NLP',
    chunks: 53,
    slides: 55,
    summary: 'Sequence modelling with recurrent state, backpropagation through time, the vanishing-gradient problem, and gated architectures.',
    topics: ['Recurrent computation', 'BPTT', 'Vanishing gradients', 'LSTM gates', 'GRUs', 'Sequence labelling'],
    objectives: [
      'Unroll an RNN and trace gradients through time.',
      'Explain how LSTM gates regulate information flow.',
      'Diagnose exploding and vanishing gradients in sequence models.',
    ],
    practiceTopic: 'Recurrent Neural Networks and LSTMs',
  },
  {
    number: 9,
    slug: 'ch-09',
    title: 'The Transformer',
    shortTitle: 'The Transformer',
    document: 'Chapter 09_The Transformer',
    stage: 'Transformers & LLMs',
    chunks: 67,
    slides: 69,
    summary: 'Scaled dot-product attention, multi-head self-attention, positional information, and the encoder–decoder architecture behind modern NLP.',
    topics: ['Scaled dot-product attention', 'Self-attention', 'Multi-head attention', 'Positional encoding', 'Encoder–decoder stacks', 'Residuals & layer norm'],
    objectives: [
      'Derive why attention scores are divided by √dₖ.',
      'Trace tensor shapes through a multi-head attention block.',
      'Explain the role of positional encoding and residual connections.',
    ],
    practiceTopic: 'Self-Attention and Multi-Head Attention',
    labTaskId: 'task_02_attention',
  },
  {
    number: 10,
    slug: 'ch-10',
    title: 'Large Language Models',
    shortTitle: 'Large Language Models',
    document: 'Chapter 10_Large Language Models',
    stage: 'Transformers & LLMs',
    chunks: 63,
    slides: 68,
    summary: 'Pretraining objectives, scaling behaviour, prompting and in-context learning, instruction tuning, and how LLMs are evaluated.',
    topics: ['Pretraining', 'Scaling laws', 'Prompting', 'In-context learning', 'Instruction tuning', 'Evaluation & alignment'],
    objectives: [
      'Compare causal and masked pretraining objectives.',
      'Explain emergent behaviour and the limits of scaling claims.',
      'Design prompts and evaluation protocols for an LLM task.',
    ],
    practiceTopic: 'Large Language Models and Prompting',
  },
  {
    number: 11,
    slug: 'ch-11',
    title: 'Masked Language Models',
    shortTitle: 'Masked Language Models',
    document: 'Chapter 11_Masked Language Models',
    stage: 'Transformers & LLMs',
    chunks: 30,
    slides: 31,
    summary: 'Bidirectional Transformer encoders, masked language modelling, and the fine-tuning recipe that made pretrained representations ubiquitous.',
    topics: ['Bidirectional encoders', 'Masked language modelling', 'BERT', 'Fine-tuning', 'Span masking', 'Encoder vs decoder models'],
    objectives: [
      'Explain why bidirectional context requires a masked objective.',
      'Describe the BERT pretraining and fine-tuning pipeline.',
      'Choose between encoder-only and decoder-only architectures.',
    ],
    practiceTopic: 'Masked Language Models (BERT) vs Causal (GPT)',
  },
  {
    number: 14,
    slug: 'ch-14',
    title: 'Question Answering, Information Retrieval & RAG',
    shortTitle: 'QA, IR & RAG',
    document: 'Chapter 14_Question Answering, Information Retrievak and RAG',
    stage: 'Applications',
    chunks: 46,
    slides: 46,
    summary: 'Retrieval and reading for question answering, sparse and dense retrieval, and retrieval-augmented generation grounded in source documents.',
    topics: ['Question answering systems', 'Information retrieval', 'BM25', 'Dense retrieval', 'Retrieval-augmented generation', 'Answer evaluation'],
    objectives: [
      'Distinguish retrieval, reading and generative QA architectures.',
      'Compare sparse and dense retrieval on recall and cost.',
      'Design a RAG pipeline with measurable grounding.',
    ],
    practiceTopic: 'Question Answering, Information Retrieval and RAG',
  },
  {
    number: 18,
    slug: 'ch-18',
    title: 'Context-Free Grammars & Constituency Parsing',
    shortTitle: 'CFGs & CKY Parsing',
    document: 'Chapter 18_Context-Free Grammars and Constituency Parsing',
    stage: 'Parsing',
    chunks: 59,
    slides: 61,
    summary: 'Formal syntax with context-free grammars, constituency trees, grammar ambiguity, Chomsky Normal Form, and the CKY parsing algorithm.',
    topics: ['Syntax & constituency', 'Context-free grammars', 'Parse trees', 'Grammar ambiguity', 'Chomsky Normal Form', 'CKY parsing'],
    objectives: [
      'Write a CFG for a small fragment of English.',
      'Convert a grammar to Chomsky Normal Form.',
      'Run CKY by hand and interpret the resulting parse forest.',
    ],
    practiceTopic: 'Chomsky Normal Form and CKY Parsing',
  },
  {
    number: 19,
    slug: 'ch-19',
    title: 'Dependency Parsing',
    shortTitle: 'Dependency Parsing',
    document: 'Chapter 19_Dependency Parsing',
    stage: 'Parsing',
    chunks: 20,
    slides: 34,
    summary: 'Dependency grammar formalisms, labelled dependency trees, transition-based and graph-based parsers, and attachment evaluation.',
    topics: ['Dependency grammars', 'Dependency trees', 'Transition-based parsing', 'Graph-based parsing', 'Projectivity', 'UAS & LAS evaluation'],
    objectives: [
      'Represent a sentence as a labelled dependency tree.',
      'Compare transition-based and graph-based parsing.',
      'Evaluate attachment accuracy with UAS and LAS.',
    ],
    practiceTopic: 'Dependency Parsing and Dependency Grammars',
  },
  {
    number: null,
    slug: 'appendix-allreduce',
    title: 'Distributed Deep Learning: All-Reduce',
    shortTitle: 'Distributed Training',
    document: 'Distributed Deep Learning - All Reduce Algorithm',
    stage: 'Appendix',
    chunks: 3,
    slides: 3,
    summary: 'A short appendix on data-parallel training and the all-reduce primitive used to synchronise gradients across workers.',
    topics: ['Data parallelism', 'Gradient aggregation', 'Ring all-reduce', 'Communication cost'],
    objectives: [
      'Explain why gradients must be synchronised across workers.',
      'Describe the ring all-reduce communication pattern.',
    ],
    practiceTopic: 'Distributed Training and All-Reduce',
  },
];

export const STAGES: Array<{ name: ChapterStage; description: string }> = [
  { name: 'Foundations', description: 'Language structure, text processing and string algorithms.' },
  { name: 'Statistical NLP', description: 'Probabilistic models, classification and vector semantics.' },
  { name: 'Neural NLP', description: 'Representation learning and sequence models.' },
  { name: 'Transformers & LLMs', description: 'Attention, pretraining and modern language models.' },
  { name: 'Applications', description: 'Retrieval, question answering and grounded generation.' },
  { name: 'Parsing', description: 'Formal syntax and syntactic structure prediction.' },
  { name: 'Appendix', description: 'Supporting systems material.' },
];

export const PRACTICE_TOPICS = [
  'Self-Attention and Multi-Head Attention',
  'Language Modeling and Perplexity',
  'Naive Bayes with Laplace Smoothing',
  'Chomsky Normal Form and CKY Parsing',
  'Vector Semantics and Cosine Similarity',
  'Recurrent Neural Networks and LSTMs',
  'Byte-Pair Encoding (BPE) & Edit Distance',
  'Masked Language Models (BERT) vs Causal (GPT)',
  'Logistic Regression and Gradient Descent',
  'Neural Networks and Backpropagation',
  'Large Language Models and Prompting',
  'Question Answering, Information Retrieval and RAG',
  'Dependency Parsing and Dependency Grammars',
  'Introduction to NLP and Language Structure',
];

export const TOTAL_CHUNKS = CHAPTERS.reduce((sum, c) => sum + c.chunks, 0) + 28; // + exam/quiz chunks

export function getChapter(number: number | null | undefined): Chapter | undefined {
  if (number == null) return undefined;
  return CHAPTERS.find((c) => c.number === number);
}

export function getChapterByPracticeTopic(topic: string): Chapter | undefined {
  return CHAPTERS.find((c) => c.practiceTopic === topic);
}

export function getNextChapter(last: number | null): Chapter {
  if (last == null) return CHAPTERS[0];
  const index = CHAPTERS.findIndex((c) => c.number === last);
  return CHAPTERS[Math.min(index + 1, CHAPTERS.length - 1)] ?? CHAPTERS[0];
}

export function chapterLabel(chapter: Pick<Chapter, 'number' | 'shortTitle'>): string {
  return chapter.number ? `Chapter ${String(chapter.number).padStart(2, '0')}` : 'Appendix';
}
