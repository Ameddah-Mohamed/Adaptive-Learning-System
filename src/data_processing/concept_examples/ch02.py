"""Chapter 2 (Regular expressions, tokenization, edit distance) concept examples."""

CHAPTER = 2
PREFIX = "CONCEPT-TXT"
SOURCE = "Chapter 02_Regular Expressions, Tokenization, Edit Distance (slides)"

TRAIN = [
("e", "Regular expressions", "txt/what-is-regex", "3-4, 15",
 "What are regular expressions and why do we still learn them when we have neural models?",
 r"""A **regular expression (regex)** is a formal language for specifying text strings: a pattern that describes a *set* of strings. For example, `[wW]oodchucks?` matches *woodchuck*, *Woodchuck*, *woodchucks* and *Woodchucks*.

**Why they still matter:**

- **They are part of almost every text-processing task**, including the pipelines of large neural language models: cleaning and formatting text, pre-processing, tokenisation rules.
- **Searching and extraction:** finding dates, prices, emails or URLs, web scraping, reformatting data.
- **Data analysis:** quickly counting or filtering patterns in a corpus before (or instead of) training anything.

**What they are not:** a general NLP solution. A regex cannot understand meaning or resolve ambiguity; for that we use the larger systems seen later in the course. But regexes are a precise, cheap and transparent tool, widely used in industry and academia, and they often sit inside those larger systems."""),

("e", "Regex disjunction with brackets", "txt/brackets-ranges", "5",
 "How do square brackets and ranges work in regular expressions?",
 r"""**Square brackets `[...]` match exactly one character from the set inside.**

| Pattern | Matches |
|---|---|
| `[wW]oodchuck` | *Woodchuck* or *woodchuck* |
| `[1234567890]` | any one digit |

**A dash inside the brackets gives a range**, so you don't have to list every character:

| Pattern | Matches | Example match |
|---|---|---|
| `[A-Z]` | one upper-case letter | **D**renched Blossoms |
| `[a-z]` | one lower-case letter | **m**y beans were impatient |
| `[0-9]` | one digit | Chapter **1**: Down the Rabbit Hole |

Things to remember:

- Brackets always stand for **one** character. `[wW]oodchuck` is 9 characters long, not 10.
- Ranges follow character codes, so `[A-Za-z]` is needed for all letters, in either case.
- To match a sequence of such characters, add repetition: `[0-9]+` is one or more digits."""),

("e", "Negation in character classes", "txt/negation", "6",
 "How does `[^...]` work in a regex, and when does `^` not mean negation?",
 r"""**A caret as the first character inside brackets negates the set:** the class matches any single character that is *not* listed.

| Pattern | Matches |
|---|---|
| `[^A-Z]` | any character that is not an upper-case letter |
| `[^Ss]` | any character except *S* and *s* |
| `[^.]` | any character except a period |

**The caret negates only when it is first inside the brackets.**

- `[e^]` matches either *e* or a literal *^* ("Look up **^** now").
- Outside brackets, `^` is an **anchor** meaning "start of line", a completely different role.

**Special characters lose their meaning inside brackets.** `.`, `*`, `+` and `?` are literal there, so `[^.]` means "not a period", not "not any character".

A common use: `[^a-zA-Z]` finds the non-letter characters that separate words, which is the basis of simple space-and-punctuation tokenisation."""),

("e", "Regex shorthand classes", "txt/aliases", "7",
 "What do `\\d`, `\\w` and `\\s` mean in regular expressions?",
 r"""They are **shorthand aliases** for common character classes. Each lower-case alias has an upper-case version that is its **negation**.

| Alias | Expansion | Meaning |
|---|---|---|
| `\d` | `[0-9]` | any digit |
| `\D` | `[^0-9]` | any non-digit |
| `\w` | `[a-zA-Z0-9_]` | any alphanumeric character or underscore (a "word" character) |
| `\W` | `[^\w]` | anything that is not a word character |
| `\s` | whitespace class | whitespace: space, tab, newline, carriage return, form feed |
| `\S` | `[^\s]` | any non-whitespace character |

Examples: `\d+` matches *451* in "Fahrenheit 451"; `\W` matches the *!* in "Look!".

They make patterns shorter and easier to read. `\w+` is a rough "word" pattern, although it would split *don't* and *U.S.A.*, which is why real tokenisers need more careful rules."""),

("c", "Pipe disjunction vs bracket disjunction", "txt/pipe-vs-brackets", "8",
 "What's the difference between using the pipe `|` and using square brackets for 'or' in a regex?",
 r"""Both express disjunction ("this or that"), but at different scales.

| | Square brackets `[...]` | Pipe `|` |
|---|---|---|
| Chooses between | **single characters** | **whole strings or sub-patterns** |
| Example | `[wW]oodchuck` | `groundhog|woodchuck` |
| Matches | *woodchuck* or *Woodchuck* | the word *groundhog* or the word *woodchuck* |

For single characters they are equivalent: `a|b|c` is the same as `[abc]`.

But brackets **cannot** express "groundhog or woodchuck", because they always match exactly one character. That needs the pipe.

They can be combined: `[gG]roundhog|[Ww]oodchuck` matches all four capitalisations of the two names.

**Watch the precedence.** The pipe has the lowest precedence, so `gupp(y|ies)` needs parentheses. Without them, `guppy|ies` means "*guppy* or *ies*", not "*guppy* or *guppies*"."""),

("c", "Kleene star vs Kleene plus", "txt/star-vs-plus", "9",
 "What's the difference between `*`, `+`, `?` and `.` in regular expressions?",
 r"""All four control **what** or **how many** characters are matched.

| Operator | Meaning | Example | Matches |
|---|---|---|---|
| `.` | any single character (wildcard) | `beg.n` | *begin*, *begun*, *beg3n*, *beg n* |
| `?` | previous character optional (0 or 1) | `woodchucks?` | *woodchuck*, *woodchucks* |
| `*` | **0 or more** of the previous character | `to*` | *t*, *to*, *too*, *tooo* |
| `+` | **1 or more** of the previous character | `to+` | *to*, *too*, *tooo* (not *t*) |

The key contrast is **`*` vs `+`**. The Kleene star accepts **zero** occurrences, so `to*` matches a lone *t*. The Kleene plus needs at least one. In fact `x+` is the same as `xx*`.

Common combination: `.*` means "any string, including the empty one". ELIZA-style rules like `.* I'M (depressed|sad) .*` use it to ignore everything around the key phrase.

The operators apply to the **single preceding character** unless you group with parentheses: `(ab)+` repeats *ab*."""),

("c", "Caret as anchor vs caret as negation", "txt/caret-anchor-vs-negation", "6, 10",
 "The caret `^` seems to mean two different things in regex. How do I tell them apart?",
 r"""The meaning depends on **where** it appears.

**Outside brackets: anchor for the start of the line.** It matches a position, not a character.
- `^[A-Z]` matches an upper-case letter **at the start** of a line: "**P**alo Alto".
- Its partner is `$`, the end-of-line anchor: `\.$` matches a period at the very end, as in "The end**.**"

**First inside brackets: negation.**
- `[^A-Z]` matches any character that is **not** upper-case.

**Anywhere else inside brackets: a literal caret.**
- `[e^]` matches *e* or *^*.

Both meanings can appear in one pattern. `^[^A-Za-z]` means "a line that **starts with** a character that is **not** a letter", which matches the *1* in `1 "Hello"`.

So read it like this: a caret right after `[` negates; a caret at the start of a pattern anchors."""),

("e", "Raw strings for Python regex", "txt/raw-strings", "11",
 "Why should I write Python regular expressions as raw strings like r\"\\d+\"?",
 r"""Because **Python and the regex engine both use the backslash** as an escape character, and Python processes it first.

In a normal Python string:
- `"\n"` is converted by Python into a newline character before the regex engine ever sees it.
- To pass the regex `\d+` you must write `"\\d+"`: Python turns `\\` into one backslash.
- To match a literal backslash in the text, you would need `"\\\\"`.

This is error-prone and hard to read.

**A raw string `r"..."` tells Python not to interpret backslashes.** The string reaches the regex engine exactly as written:

- `r"\d+"` matches one or more digits.
- `r"[tT]he"` matches *the* or *The*.
- `r"(\d+)"` with replacement `r"<\1>"` puts angle brackets around numbers. Without the `r`, `"\1"` would become a control character, not a back-reference.

Rule of thumb: **always** use raw strings for regex patterns and replacement strings in Python."""),

("e", "Iterative regex development", "txt/the-example", "12-13",
 "How should I go about writing a regex to find every 'the' in a text? My first try keeps missing or over-matching.",
 r"""That is normal: writing a regex is **iterative**, and each version fixes errors from the previous one. The slides' sequence:

1. `the` misses capitalised cases like *The* at the start of a sentence.
2. `[tT]he` now matches *The*, but also *the* inside *other*, *there*, *then* and *Theology*.
3. `\W[tT]he\W` requires a non-word character on each side, so only the standalone word matches.

Each step fixes one of **two kinds of error**:

- **False negatives:** strings we *should* have matched but didn't (*The* in step 1).
- **False positives:** strings we matched but *shouldn't* have (*other*, *there* in step 2).

Remaining issues: `\W` needs an actual character, so step 3 misses *the* at the very start or end of a line. One fix is `(^|\W)[tT]he(\W|$)`, or a word boundary `\b`.

The general method: test on real text, look at both kinds of error, refine, repeat."""),

("c", "Precision vs recall", "txt/precision-vs-recall", "13-14",
 "When refining a regex, what do precision and recall mean, and why do they pull against each other?",
 r"""The slides call these **two antagonistic efforts** that every NLP system has to balance.

**Recall (coverage):** of everything that *should* be matched, how much did we find? Raising recall means **minimising false negatives**.
- `[tT]he` has higher recall than `the` because it also finds *The*.

**Precision (accuracy):** of everything we matched, how much is correct? Raising precision means **minimising false positives**.
- `\W[tT]he\W` has higher precision than `[tT]he` because it no longer matches *other* or *there*.

**Why they conflict:**
- Making a pattern **more general** catches more true cases but also more wrong ones: recall up, precision down.
- Making it **more specific** removes wrong matches but can lose true ones: precision up, recall down. Step 3 above misses *the* at line edges.

Which matters more depends on the application. A search engine may prefer recall; a system that automatically edits text should prefer precision. The same trade-off reappears in classifier evaluation in Chapter 4."""),

("e", "Substitutions and capture groups", "txt/substitution-groups", "17-18",
 "How do regex substitutions with capture groups like `\\1` work?",
 r"""**Substitution** replaces whatever a regex matches with another string.

- Unix: `s/colour/color/`
- Python: `re.sub(r'colour', 'color', text)` turns "The colour of the sky" into "The color of the sky".

**Capture groups** let the replacement reuse part of the match.

- Parentheses `( )` store what they match in a numbered **register**: 1, 2, 3...
- `\1` refers to the contents of register 1 (in the pattern or in the replacement).

Example: put angle brackets around every number.

```
s/([0-9]+)/<\1>/          # Unix
re.sub(r'(\d+)', r'<\1>', text)   # Python
```

"the 35 boxes" becomes "the <35> boxes": `(\d+)` captures *35*, and `<\1>` writes it back between the brackets.

**Several registers:** `the (.*)er they (.*), the \1er we \2` matches "the faster they ran, the faster we ran", but not "...the faster we ate". Here `\1` must repeat *fast* and `\2` must repeat *ran* exactly."""),

("c", "Capturing vs non-capturing groups", "txt/capturing-vs-noncapturing", "19, 21",
 "When should I use a non-capturing group `(?:...)` instead of normal parentheses?",
 r"""Parentheses have **two functions**: they **group** terms (for `|` or repetition), and they **capture** the match into a numbered register.

**Normal (capturing) group `( )`:** groups *and* stores the match, so `\1`, `\2` can refer to it.

**Non-capturing group `(?: )`:** **groups only**. Nothing is stored and the register numbers are not used up.

Use a non-capturing group when you need parentheses for grouping but don't want to refer back to that part.

The slides' example:

```
/(?:some|a few) (people|cats) like some \1/
```

- `(?:some|a few)` only groups the alternatives.
- `(people|cats)` is therefore register **1**, so `\1` refers to *people* or *cats*.

It matches "some cats like some cats", but not "some cats like some people".

With a capturing first group, *some|a few* would become register 1, and you would have to write `\2` instead. Non-capturing groups keep numbering simple and save a little memory."""),

("c", "Lemma vs word form", "txt/lemma-vs-wordform", "27",
 "What's the difference between a lemma and a word form? Are 'cat' and 'cats' the same word?",
 r"""It depends which notion of "word" you use.

**Lemma:** a set of words with the **same stem, the same part of speech and roughly the same word sense**. It is the dictionary headword.
- *cat* and *cats* have the **same lemma** (*cat*).
- *am*, *are*, *is* share the lemma *be*.

**Word form:** the **full inflected surface form** as it appears in text.
- *cat* and *cats* are **different word forms**.

**Why the choice matters:**
- For **counting vocabulary** or training a language model, word forms are usually used: *cats* behaves differently from *cat* in a sentence.
- For **search** and morphologically rich languages, merging forms into lemmas helps. A query for *cat* should find documents with *cats*, and data sparsity drops.

Another subtlety from the slides: in "I do uh main- mainly business data processing", are the fragment *main-* and the filled pause *uh* words? For speech transcripts, that is a design decision too."""),

("c", "Types vs tokens", "txt/types-vs-tokens", "28",
 "Can you explain types vs tokens with an example? I keep mixing them up.",
 r"""- **Token:** an **instance** of a word in running text. Every occurrence counts.
- **Type:** an **element of the vocabulary**: a distinct word. Repeats count once.

The slides' sentence:

> they lay back on the Hassi Dalla3ah grass and looked at the stars and their

- **Tokens:** 15 words in running text.
- **Types:** *the* and *and* each occur twice, so 15 − 2 = **13** distinct types.

The answers in brackets on the slide show that counting depends on **decisions**:

- Treat *Hassi Dalla3ah* (a place name) as one multiword token: **14 tokens and 12 types**.
- If *they* and *their* are counted as one lemma, the type count drops again (11).

**Notation:** $N$ is the number of tokens, $V$ is the vocabulary (set of types), and $|V|$ is its size.

The distinction matters everywhere: N-gram counts are over tokens, while the vocabulary size $|V|$ appears in add-one smoothing."""),

("e", "Heaps' law", "txt/heaps-law", "29",
 "What is Heaps' law and what does it tell us about vocabulary size?",
 r"""**Heaps' law** (also called **Herdan's law**) describes how the vocabulary grows with corpus size:

$$|V| = kN^{\beta}$$

- $N$ is the number of tokens, $|V|$ the number of types.
- $k$ and $\beta$ are empirical constants. Typically $10 < k < 100$ and $0.67 < \beta < 0.75$.

**What it tells us:** since $\beta > 0.5$, the vocabulary grows **faster than the square root** of the corpus size, but slower than linearly. It **never stops growing**: more text always brings new words (names, rare words, typos, new coinages).

The slides' examples:

| Corpus | Tokens $N$ | Types $|V|$ |
|---|---|---|
| Switchboard conversations | 2.4 million | 20 thousand |
| Shakespeare | 884,000 | 31 thousand |
| COCA | 440 million | 2 million |
| Google N-grams | 1 trillion | 13+ million |

**Consequence:** any fixed vocabulary will meet unknown words at test time. This motivates the `<UNK>` token in N-gram models and **subword tokenisation** (BPE) in modern models."""),

("e", "How corpora vary", "txt/corpus-variation", "30-31",
 "The slides say 'words don't appear out of nowhere'. What are the dimensions along which corpora vary?",
 r"""Every text is produced by a specific writer, at a specific time, in a specific variety of a specific language, for a specific function. Corpora therefore vary along several dimensions:

- **Language:** about 7,097 languages exist. Most NLP resources cover only a few of them.
- **Variety:** dialects and sociolects, e.g. African American English, where tweets may contain forms like *iont* ("I don't").
- **Code switching:** speakers mix languages within a sentence, e.g. Spanish/English "Por primera vez veo a @username actually being hateful!" or Hindi/English. Algerian Darija mixed with French is another familiar case.
- **Genre:** newswire, fiction, scientific articles, Wikipedia, social media.
- **Author demographics:** age, gender, ethnicity and so on.

**Why it matters:** a model learns the language *of its training corpus*. A tokeniser, tagger or language model trained on newswire will perform worse on tweets, dialect or code-switched text. That is why choosing and documenting the corpus is a key design decision."""),

("e", "Text normalisation and space-based tokenisation", "txt/normalisation-steps", "33-34",
 "What does text normalisation involve, and how far does splitting on spaces get us?",
 r"""**Every NLP task needs some text normalisation**, usually in three steps:

1. **Tokenising**, i.e. segmenting the text into words.
2. **Normalising word formats** (case folding, lemmatisation or stemming).
3. **Segmenting** the text into sentences.

**Space-based tokenisation** is the simplest way to do step 1:

- It works for writing systems that put spaces between words: Latin, Arabic, Cyrillic, Greek and so on.
- Split the text at spaces, and optionally at punctuation as well.

**Its limits:**

- Punctuation cannot always be split off: *Ph.D.*, *AT&T*, prices, dates, URLs, hashtags, email addresses.
- Clitics hide inside words: *we're*, *j'ai*, *l'honneur*.
- Multiword expressions such as *rock 'n' roll* or *Hassi Dalla3ah* may be better kept as one token.
- Languages such as Chinese, Japanese and Thai don't use spaces between words at all.

So space-based tokenisation is a useful baseline, but real tokenisers use more careful rules, or learned subword vocabularies like BPE."""),

("e", "Issues in tokenisation", "txt/tokenisation-issues", "39",
 "Why can't a tokenizer just remove all punctuation and split on spaces?",
 r"""Because punctuation is often **part of a token**, and spaces don't always mark word boundaries.

**Punctuation that must be kept:**
- abbreviations: *m.p.h.*, *Ph.D.*, *AT&T*
- prices: `$45.55`
- dates: *01/02/06*
- URLs: *http://www.stanford.edu*
- hashtags: *#nlproc*
- email addresses: *someone@cs.colorado.edu*

Removing the punctuation would destroy all of these, or split them into meaningless pieces.

**Clitics:** words that cannot stand alone and attach to another word. Examples: *'re* (are) in *we're*, French *je* in *j'ai*, *le* in *l'honneur*. A tokeniser may need to split them off to recover *we* + *are*.

**Multiword expressions (MWEs):** should *Hassi Dalla3ah* or *rock 'n' roll* be one token? They have a single meaning, but they contain spaces.

These decisions depend on the application, which is why tokenisers are usually built from carefully ordered **regular expressions** (or learned from data), not from a single split rule."""),

("e", "Regex-based tokenisation in NLTK", "txt/nltk-tokenizer", "40",
 "How does NLTK's regexp tokenizer handle something like 'That U.S.A. poster-print costs $12.40...'?",
 r"""It uses **one verbose regex with several alternatives**, tried in order. Each alternative describes one kind of token:

1. **Abbreviations:** `([A-Z]\.)+` keeps *U.S.A.* in one piece.
2. **Words with optional internal hyphens:** `\w+(-\w+)*` gives *poster-print*.
3. **Currency and percentages**, e.g. `\$?\d+(\.\d+)?%?`, gives `$12.40`.
4. **Ellipsis:** `\.\.\.` keeps *...* together.
5. **Single punctuation marks** as separate tokens.

The result:

```
['That', 'U.S.A.', 'poster-print', 'costs', '$12.40', '...']
```

Why it works: the **specific patterns come first**. If the generic "word" pattern ran first, *U.S.A.* would be split into *U*, *.*, *S*... and `$12.40` into `$`, `12`, `.`, `40`.

The `(?x)` flag allows **verbose mode**: whitespace and `#` comments inside the pattern are ignored, so each alternative can be documented on its own line.

This is the "rules" approach to tokenisation: fast and transparent, but every new token type must be added by hand."""),

("e", "BPE token learner", "txt/bpe-learner", "47-48",
 "Can you explain the Byte Pair Encoding token learner algorithm step by step?",
 r"""BPE builds a vocabulary of subword tokens **from data**, by repeatedly merging the most frequent pair of adjacent symbols.

**Start:** the vocabulary is the set of all individual characters in the corpus, and the corpus is represented as sequences of characters.

**Repeat $k$ times:**
1. Find the two symbols $t_L, t_R$ that are **most frequently adjacent** in the corpus.
2. Create a new symbol $t_{NEW} = t_L + t_R$ (concatenation) and **add it to the vocabulary**.
3. **Replace every adjacent** $t_L\ t_R$ in the corpus with $t_{NEW}$.

**Return** the vocabulary $V$.

Points to note:

- $k$, the number of merges, is a **hyperparameter**. It controls the final vocabulary size: original characters + $k$ merged tokens.
- Frequent words end up as **single tokens**; rare words remain split into **subword pieces**.
- The order of merges is also kept, because the **token segmenter** replays the merges in that order on new text.
- In practice BPE runs **inside words**, with an end-of-word symbol, so merges never cross word boundaries."""),

("e", "BPE worked example", "txt/bpe-example", "50-54",
 "Can you walk through the BPE example with low, lowest, newer, wider, new?",
 r"""**Corpus with counts:** 5 *low*, 2 *lowest*, 6 *newer*, 3 *wider*, 2 *new*.

After adding the end-of-word symbol `_`, the starting vocabulary is the characters: `_ d e i l n o r s t w`.

**Merges, each choosing the most frequent adjacent pair:**

1. **e r → er:** count 9 (6 in *newer* + 3 in *wider*).
2. **er _ → er_:** count 9. *newer_* and *wider_* now end in `er_`.
3. **n e → ne:** count 8 (6 *newer* + 2 *new*).
4. **ne w → new:** count 8.
5. **l o → lo:** count 7 (5 *low* + 2 *lowest*).
6. **lo w → low:** count 7.
7. **new er_ → newer_:** count 6.
8. **low _ → low_:** count 5.

**Final vocabulary:** the 11 characters plus `er, er_, ne, new, lo, low, newer_, low_`.

Notice what was learned: the frequent words *newer* and *low* became whole tokens, while the suffix *er_* became a reusable piece. A new word like *lower* can then be segmented as `low` + `er_` even though it never appeared in training."""),

("c", "BPE token learner vs token segmenter", "txt/learner-vs-segmenter", "46, 55",
 "Subword tokenizers have a token learner and a token segmenter. What does each part do?",
 r"""All subword algorithms (BPE, unigram language-model tokenisation, WordPiece) have the same two parts.

**Token learner (training time)**
- **Input:** a raw training corpus.
- **Output:** a vocabulary, plus for BPE the **ordered list of merges**.
- It uses **training-corpus frequencies** to decide which merges to make.

**Token segmenter (test time)**
- **Input:** a raw test sentence and the learned vocabulary and merges.
- **Output:** the sentence split into tokens.
- For BPE, it **replays the learned merges greedily, in the order they were learned**: first every `e r` becomes `er`, then every `er _` becomes `er_`, and so on.
- **Test-data frequencies play no role**. Only the training frequencies that fixed the merge order matter.

**Example** with the merges learned from the *low / newer / wider* corpus:
- `n e w e r _` becomes **newer_**, a single token.
- `l o w e r _` becomes **low er_**, two tokens, although *lower* was never seen in training.

Separating the two parts means the vocabulary is learned once and applied consistently to any new text."""),

("e", "End-of-word symbol in BPE", "txt/end-of-word", "49",
 "Why does BPE add a special end-of-word symbol before learning merges?",
 r"""Most subword algorithms run **inside space-separated words**. The end-of-word symbol (written `_` or `</w>`) marks where each word ends, and that information matters:

- **It distinguishes word-final pieces from word-internal ones.** `er_` (as in *newer*, *wider*) is a different token from `er` (as in *eraser*). The model learns that some pieces are typically suffixes.
- **It lets the original words be recovered.** After segmenting, the symbols show where one word stops and the next begins, so the text can be detokenised.
- **Merges never cross words**, because the corpus is processed word by word.

The pre-processing step from the slides:

```
def add_end_of_word_symbol(text):
    words = text.split()
    return ' '.join([word + '__' for word in words])
```

Each word is then split into characters, giving entries like `l o w _` and `n e w e r _`.

In the worked example, the merges `er _ → er_` and `low _ → low_` only happen because the end-of-word symbol is there."""),

("c", "Whitespace vs character vs subword tokenisation", "txt/tokenisation-strategies", "41-45",
 "Compare whitespace tokenization, single-character tokenization and subword tokenization like BPE.",
 r"""| | Whitespace (words) | Single characters | Subwords (BPE etc.) |
|---|---|---|---|
| Unit | text between spaces | each character | frequent words + frequent word pieces |
| Vocabulary size | huge, and keeps growing (Heaps' law) | tiny and fixed | chosen: characters + $k$ merges |
| Unknown words | yes: an unseen word becomes `<UNK>` | none | almost none: rare words split into known pieces |
| Sequence length | short | very long | in between |
| Meaning per token | high | low | medium; pieces are often morphemes |
| Languages without spaces | doesn't work | works (common for Chinese) | works |

**Whitespace** is simple, but fails on Chinese, Japanese and Thai and leaves the unknown-word problem.

**Characters** remove unknown words, but each token carries little meaning and sequences become long, which is costly for neural models.

**Subword tokenisation** lets **the data decide**. Frequent words like *newer* stay whole, rare words split into meaningful pieces like *low* + *er_*. That compromise is why BPE and its relatives are used by modern LLMs."""),

("e", "BPE tokens and morphemes", "txt/bpe-morphemes", "56",
 "Why do the subword tokens learned by BPE often look like morphemes?",
 r"""A **morpheme** is the smallest meaning-bearing unit of a language. *Unlikeliest* has three: *un-*, *likely* and *-est*.

BPE knows nothing about meaning. It only merges **frequent adjacent pairs**. But in real text, the character sequences that recur across *many different words* are exactly the **affixes and stems**:

- *-er*, *-est*, *-ing*, *-ed*, *-s* attach to thousands of words,
- *un-*, *re-* and common stems like *low* or *new* repeat in many forms.

So high-frequency pieces tend to line up with morphemes. In the slides' example, BPE learned `er_` (a comparative suffix) and `low` (a stem) and then segmented the unseen *lower* as `low` + `er_`.

**Caveat:** the alignment is only approximate. BPE can produce pieces that cut across morpheme boundaries, or that merge a whole frequent word with no internal analysis. It is a statistical approximation of morphology, not a morphological parser."""),

("c", "Lemmatisation vs stemming", "txt/lemmatisation-vs-stemming", "59-62",
 "What's the difference between lemmatization and stemming?",
 r"""Both reduce word variants to a shared form, but they differ in how carefully.

**Lemmatisation:** maps each word to its **lemma**, the dictionary headword.
- *am, are, is* → *be*; *car, cars, car's, cars'* → *car*; Spanish *quiero*, *quieres* → *querer*.
- "He is reading detective stories" → "He be read detective story".
- Done by **morphological parsing**: the word is analysed into stem and affixes, using knowledge of the language.
- The output is a real word, and irregular forms are handled.

**Stemming:** **chops off affixes crudely** with rules.
- Porter stemmer rules: *-ational* → *-ate* (*relational* → *relate*), *-sses* → *-ss* (*grasses* → *grass*), *-ing* → nothing if the stem has a vowel (*motoring* → *motor*).
- Output can be a non-word: *Billy* → *Billi*, *accurate* → *accur*, *copy* → *copi*.
- Cannot relate *am* to *be*.

**Trade-off:** stemming is fast, simple and needs no dictionary, which is often good enough for information retrieval. Lemmatisation is more accurate, but needs more linguistic resources."""),

("e", "Porter stemmer", "txt/porter", "61-62",
 "How does the Porter stemmer work?",
 r"""The Porter stemmer reduces words to stems with a **cascade of rewrite rules**: the rules are grouped into passes, and the output of each pass is the input of the next.

Sample rules from the slides:

| Rule | Example |
|---|---|
| *-ational* → *-ate* | *relational* → *relate* |
| *-ing* → ε (nothing) **if the stem contains a vowel** | *motoring* → *motor*, but *sing* stays *sing* |
| *-sses* → *-ss* | *grasses* → *grass* |

The vowel condition prevents absurd cuts like *sing* → *s*.

Applied to a passage from *Treasure Island*, the output looks like:

> *Thi wa not the map we found in Billi Bone s chest but an accur copi complet in all thing name...*

The stems are often **not real words** (*thi*, *accur*, *copi*), but that doesn't matter for its main use, **information retrieval**: what matters is that *accurate* and *accuracy* map to the same stem so they match each other.

Limits: it is English-specific, it over-stems some words and under-stems others, and it ignores irregular forms."""),

("e", "Morphemes and morphological parsing", "txt/morphological-parsing", "60",
 "What are stems and affixes, and what does a morphological parser output?",
 r"""**Morphemes** are the small meaningful units that make up words. There are two kinds:

- **Stems:** the core meaning-bearing units. *cat* in *cats*, *happy* in *unhappiness*.
- **Affixes:** parts attached to stems, often with grammatical functions. *-s* (plural), *un-* (negation), *-ness* (makes a noun).

A **morphological parser** splits a word into its morphemes and identifies what each contributes:

- *cats* → stem **cat** + **-s** (plural).
- Spanish *amaren* ("if in the future they would love") → stem **amar** ("to love") + features **3PL** (third person plural) and **future subjunctive**.

So the output is not just a shorter string: it is the **lemma plus grammatical features**. This is what makes proper **lemmatisation** possible, since you need to know that *amaren* is a form of *amar* to map it to its lemma.

Morphology matters much more in languages like Spanish, Arabic or Turkish, where one word can carry person, number, tense and mood all at once."""),

("e", "Sentence segmentation", "txt/sentence-segmentation", "64",
 "How is sentence segmentation done, and why is the period the hard part?",
 r"""**Question marks and exclamation marks** are mostly unambiguous sentence ends. **The period is very ambiguous.** It can be:

- a **sentence boundary**,
- part of an **abbreviation**: *Inc.*, *Dr.*, *U.S.A.*,
- part of a **number**: *.02%*, *4.3*.

**Common algorithm:**

1. **Tokenise first.** Use rules or a machine-learning classifier to decide, for each period, whether it is (a) **part of the word** or (b) a **sentence boundary**.
2. An **abbreviation dictionary** helps: if the token before the period is a known abbreviation like *Dr*, the period probably belongs to it.
3. **Then segment with rules** based on this tokenisation: a boundary-period, `?` or `!` ends a sentence.

Hard cases remain. In "He works at Apple Inc. The company is big", the period after *Inc.* is **both** an abbreviation and a sentence end. That is why classifiers use features such as whether the next word is capitalised."""),

("e", "Minimum edit distance definition", "txt/med-definition", "66-69",
 "What is minimum edit distance, and why is the distance between intention and execution 5 or 8?",
 r"""**Minimum edit distance** between two strings is the minimum number of editing operations needed to transform one into the other. The operations are:

- **Insertion** of a character,
- **Deletion** of a character,
- **Substitution** of one character for another.

It measures **string similarity**: spell correction (is *graffe* closest to *graf*, *graft*, *grail* or *giraffe*?), DNA sequence alignment, MT and speech-recognition evaluation.

**intention → execution**, with the best alignment:

```
I N T E * N T I O N
* E X E C U T I O N
d s s   i s
```

That is 1 deletion (*i*), 3 substitutions (*n→e*, *t→x*, *n→u*), 1 insertion (*c*), and 5 matches.

- **Each operation costs 1:** 1 + 3 + 1 = **5**.
- **Levenshtein costs (substitution = 2):** 1 + 3×2 + 1 = **8**.

A substitution costing 2 makes sense because it equals a deletion plus an insertion. The final cell of the dynamic-programming table for these two words is indeed 8."""),

("e", "Dynamic programming for edit distance", "txt/med-recurrence", "74-79",
 "How does the dynamic programming recurrence for minimum edit distance work?",
 r"""Define $D(i,j)$ as the edit distance between the first $i$ characters of $X$ and the first $j$ characters of $Y$. The answer is $D(n,m)$.

**Initialisation:** turning a prefix into the empty string, or the reverse:

$$D(i,0) = i, \qquad D(0,j) = j$$

**Recurrence (Levenshtein costs):**

$$D(i,j) = \min \begin{cases} D(i-1,j) + 1 & \text{deletion} \\ D(i,j-1) + 1 & \text{insertion} \\ D(i-1,j-1) + \begin{cases} 2 & X(i) \neq Y(j) \\ 0 & X(i) = Y(j) \end{cases} & \text{substitution or match} \end{cases}$$

**Why it works:** the best way to align two prefixes must end in one of three ways: delete $X(i)$, insert $Y(j)$, or align $X(i)$ with $Y(j)$. Each option reuses an already-computed smaller subproblem.

**Bottom-up:** fill the table from $D(0,0)$ upwards, so every cell needs only its left, lower and diagonal neighbours. For *intention* vs *execution* the top-right cell gives $D(9,9) = 8$.

This is **dynamic programming**: solve a problem by combining stored solutions to its subproblems."""),

("e", "Backtrace and alignment", "txt/backtrace", "80-84",
 "Edit distance gives a number, but how do we get the actual alignment between the two strings?",
 r"""The distance alone isn't enough: we often need to **align each character** of one string with a character (or a gap) in the other. For that we add a **backtrace**:

1. **While filling the table**, each time we compute $D(i,j)$, store a pointer `ptr(i,j)` recording **which neighbour gave the minimum**:
   - ↓ from $D(i-1,j)$: deletion,
   - ← from $D(i,j-1)$: insertion,
   - ↙ from $D(i-1,j-1)$: substitution or match.
   Several pointers can be stored if there is a tie.
2. **When we reach the end**, start from the top-right cell $D(n,m)$ and **follow the pointers back** to $D(0,0)$.
3. **Read off the alignment** from the path: each diagonal step aligns two characters, each vertical or horizontal step aligns a character with a gap.

**Complexity:**

- Time: $O(nm)$, one computation per cell.
- Space: $O(nm)$, the table and pointers.
- Backtrace: $O(n+m)$, since each step moves at least one row or column."""),

("e", "Weighted minimum edit distance", "txt/weighted-med", "85-88",
 "Why would we use weighted edit distance instead of giving every edit the same cost?",
 r"""Because **not all edits are equally likely**:

- **Spell correction:** some letters are mistyped for others much more often, e.g. neighbouring keys or similar-sounding vowels.
- **Biology:** some insertions and deletions are more likely than others.

The weights come from data, for instance a **confusion matrix of spelling errors**. `sub[X,Y]` counts how often *X* was typed instead of the correct *Y*. In the slides' matrix, *a* typed instead of *e* occurs 342 times and *e* instead of *a* 388 times, while most consonant swaps are rare.

**Weighted recurrence:** replace each constant cost with a cost that depends on the characters:

$$D(i,j) = \min \begin{cases} D(i-1,j) + del[x(i)] \\ D(i,j-1) + ins[y(j)] \\ D(i-1,j-1) + sub[x(i), y(j)] \end{cases}$$

with $D(0,0) = 0$, $D(i,0) = D(i-1,0) + del[x(i)]$ and $D(0,j) = D(0,j-1) + ins[y(j)]$.

The algorithm is unchanged; only the costs differ. Frequent, plausible errors get **low cost**, so the corrections they suggest rank higher."""),

("c", "Edit distance as search vs dynamic programming", "txt/search-vs-dp", "72-75",
 "Why don't we compute edit distance with a normal search algorithm instead of dynamic programming?",
 r"""**As a search problem:**
- **Initial state:** the word we are transforming.
- **Operators:** insert, delete, substitute.
- **Goal state:** the word we want to reach.
- **Path cost:** the number of edits, which we minimise.

This is a correct formulation, but **the space of edit sequences is huge**. A naive search would explore an enormous number of paths, and many distinct paths reach the **same intermediate state**. For example, inserting and then deleting gives the same string as doing nothing.

**Dynamic programming's insight:** we don't need every path to a state, only the **shortest path to each state**.

- A "state" is a pair of prefixes: the first $i$ characters of $X$ aligned with the first $j$ of $Y$. There are only $(n+1)(m+1)$ of them.
- $D(i,j)$ stores the best cost for each state, computed once and reused.

| | Naive search | Dynamic programming |
|---|---|---|
| Repeated states | explored many times | computed once |
| Cost | exponential | $O(nm)$ |

The same idea, keeping only the best path into each state, is used later in Viterbi decoding and CKY parsing."""),
]

EVAL = [
("e", "ELIZA", "txt/eliza", "23-25",
 "How did ELIZA manage to seem like a therapist using only regular expressions?",
 r"""ELIZA (Joseph Weizenbaum, 1966) imitated a **Rogerian psychotherapist**, a style of therapy where the therapist mostly reflects the patient's words back. That made it possible with **pattern matching plus substitution**, and no understanding at all.

Its rules are regex substitutions like:

```
s/.* I'M (depressed|sad) .*/I AM SORRY TO HEAR YOU ARE \1/
s/.* I AM (depressed|sad) .*/WHY DO YOU THINK YOU ARE \1/
s/.* all .*/IN WHAT WAY?/
s/.* always .*/CAN YOU THINK OF A SPECIFIC EXAMPLE?/
```

- `.*` ignores everything around the keyword.
- The **capture group** `(depressed|sad)` is copied back into the answer with `\1`.
- Other rules swap pronouns, so "my friend made me come here" becomes "YOUR FRIEND MADE YOU COME HERE".

The sample dialogue ("Men are all alike." → "IN WHAT WAY") looks convincing because the therapist role lets the system answer with questions and reflections.

**The lesson:** simple regex substitution can produce surprisingly human-seeming behaviour, but ELIZA has no model of meaning. Any input outside its patterns exposes it immediately."""),

("e", "Corpus datasheets", "txt/datasheets", "32",
 "What is a datasheet for a corpus and what should it document?",
 r"""A **datasheet** documents the decisions behind a corpus, so that users know what the data represents and what it doesn't. Whenever you build a corpus, you should write one.

What it records:

- **Motivation:** why was the corpus collected? By whom? Who funded it?
- **Situation:** in what situation was the text written? For example doctors' notes, legal text, parliamentary proceedings, social media.
- **Collection process:** how large is it? If it is a subsample, how was it sampled? Was there **consent**? What pre-processing was applied?
- **Annotation process:** who annotated it, with what guidelines?
- **Language variety** and **demographics** of the authors.

**Why it matters:** a model inherits the properties of its training data. If you don't know that a corpus is, say, mostly formal newswire by a narrow group of authors, you can't predict that a model trained on it will struggle with dialect, code switching or other genres, or that it may carry their biases."""),

("e", "Complex morphology", "txt/turkish-morphology", "63",
 "Why do the slides show a giant Turkish word, and what does it mean for NLP?",
 r"""The word is *Uygarlastiramadiklarimizdanmissinizcasina*: "(behaving) as if you are among those whom we could not civilize".

It is **one word built from many morphemes**:

*uygar* "civilised" + *las* "become" + *tir* "cause" + *ama* "not able" + *dik* (past) + *lar* (plural) + *imiz* (1st person plural possessive) + *dan* (ablative) + *mis* (past) + *siniz* (2nd person plural) + *casina* "as if".

Turkish is **agglutinative**: words are formed by chaining many affixes, each with one function.

**Consequences for NLP:**

- **Huge vocabularies:** a word-level model would see a different form for almost every combination, and most forms are rare or unseen.
- **Simple stemming fails:** chopping a few suffixes off, as Porter does for English, cannot recover the structure.
- **Morphological analysis is needed:** split words into stem + affixes, either with a morphological parser or approximately with **subword tokenisation** such as BPE.

Arabic, Finnish and many other languages have similarly rich morphology, so English-centred tools don't transfer directly."""),

("e", "Edit distance for evaluating MT and speech recognition", "txt/wer-alignment", "71",
 "How is edit distance used to evaluate machine translation or speech recognition output?",
 r"""We compare the **system output (hypothesis)** with a **human reference** at the **word level**, using the same insertion, deletion and substitution operations as for characters.

The slides' example:

```
R: Spokesman confirms     senior government adviser was shot
H: Spokesman said     the senior            adviser was shot dead
              S        I               D                      I
```

- **S**ubstitution: *confirms* → *said*.
- **I**nsertion: *the* and *dead* appear only in the hypothesis.
- **D**eletion: *government* is missing from the hypothesis.

Counting these edits, normalised by the reference length, gives the **word error rate (WER)**, the standard metric for speech recognition. Similar alignment-based ideas are used when comparing MT output to reference translations.

Edit distance also helps in **named entity extraction and coreference**: "IBM Inc." and "IBM", or "Stanford President John Hennessy" and "Stanford University President John Hennessy", are close in edit distance, which suggests they refer to the same entity."""),

("e", "Lookahead assertions", "txt/lookahead", "22",
 "What are lookahead assertions in regex, like `(?=...)` and `(?!...)`?",
 r"""**Lookahead assertions** check whether a pattern matches **at the current position without consuming any characters**. They are *zero-width*: the character pointer doesn't move.

- `(?=pattern)` (positive lookahead) succeeds if `pattern` **matches** next.
- `(?!pattern)` (negative lookahead) succeeds if `pattern` **does not** match next.

The slides' example: match a single word at the start of a line, **unless it starts with "Volcano"**:

```
/^(?!Volcano)[A-Za-z]+/
```

- `^` anchors at the line start.
- `(?!Volcano)` checks that the next characters are not *Volcano*, without consuming them.
- `[A-Za-z]+` then matches the word from the start.

Because the lookahead consumed nothing, the word is matched from its first letter, including words like *Vol* or *Vole*.

**Python note:** to make `^` match at the start of **every** line of a multi-line string, pass `re.MULTILINE`: `re.findall(r'^First', text, re.MULTILINE)`."""),

("e", "Unix pipeline for word counts", "txt/unix-pipeline", "35-38",
 "How does the Unix pipeline with tr, sort and uniq count word frequencies in Shakespeare?",
 r"""Each command does one small step, and the pipe `|` sends its output to the next one.

```
tr 'A-Z' 'a-z' < shakes.txt | tr -sc 'A-Za-z' '\n' | sort | uniq -c | sort -n -r
```

1. `tr 'A-Z' 'a-z'`: **case folding**, so *The* and *the* are counted together.
2. `tr -sc 'A-Za-z' '\n'`: **tokenisation**. `-c` takes the **complement** of the letter set (every non-letter), and `-s` **squeezes** repeated replacements into one, so each run of non-letters becomes a single newline. Result: one word per line.
3. `sort`: alphabetical order, so identical words become adjacent.
4. `uniq -c`: merges adjacent identical lines and **counts** them.
5. `sort -n -r`: sorts by count, highest first.

Output: *the* 23243, *i* 22225, *and* 18618, *to* 16339, *of* 15687...

**"What happened here?"** The slide also shows *d* with 8954. The tokeniser splits on apostrophes, so *I'd* or *he'd* yield a separate token *d*. It shows how crude letter-only tokenisation creates odd tokens."""),

("c", "Case folding for IR vs other applications", "txt/case-folding", "58",
 "Should I always lowercase text? When does case folding help and when does it hurt?",
 r"""**Case folding** means reducing all letters to lower case. Whether it helps depends on the application.

**Information retrieval: usually fold.**
- Users tend to type queries in lower case, so *Apple*, *apple* and *APPLE* should all match.
- Folding merges variants and reduces sparsity.
- Possible exception: upper case in mid-sentence often signals a name. *General Motors*, *Fed* vs *fed*, *SAIL* vs *sail*.

**Sentiment analysis, machine translation, information extraction: keep case.**
- Case carries information: *US* (the country) vs *us* (the pronoun).
- Capitals help recognise named entities, and all-caps can signal emphasis or strong emotion, which matters for sentiment.
- An MT system must produce correctly capitalised output.

| | Fold case | Keep case |
|---|---|---|
| Gains | more matches, smaller vocabulary, less sparsity | keeps names, acronyms and emphasis |
| Loses | *US* = *us*, *Fed* = *fed* | *The* and *the* counted separately |

So case folding is a **design decision per task**, not a default step."""),

("c", "Chinese word tokenisation: characters vs words", "txt/chinese-segmentation", "41-44",
 "How should Chinese text be tokenized when there are no spaces: by character or by word?",
 r"""Chinese words are made of characters called **hanzi**. Each character is roughly a **morpheme** (a meaning unit), and a word has about 2.4 characters on average. But **what counts as a word is complex and not agreed upon**.

The slides' sentence 姚明进入总决赛 ("Yao Ming reaches the finals") can be segmented as:

- **3 words:** 姚明 / 进入 / 总决赛 (YaoMing, reaches, finals)
- **5 words:** 姚 / 明 / 进入 / 总 / 决赛 (Yao, Ming, reaches, overall, finals)
- **7 characters:** no words at all

| | Character tokens | Word segmentation |
|---|---|---|
| Method | trivial: each hanzi is a token | needs a segmentation model |
| Ambiguity | none | different valid segmentations |
| Meaning per token | morpheme-level | word-level |

**In practice:** for Chinese it is common to **just use characters as tokens**, since each one already carries meaning. For **Thai and Japanese**, characters carry less meaning, so real **word segmentation** is needed. The standard approach is neural sequence models trained with supervised learning."""),
]
