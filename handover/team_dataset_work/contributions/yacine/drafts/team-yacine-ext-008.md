id: team-yacine-ext-008
slot: YAC-E08
record_type: extension
task_type: code_implementation
chapter: 2
lo_ids: ["2.3"]
topic: Capture groups, substitutions, lookahead; ELIZA
structure: code_implementation
difficulty: beginner
request_style: none
answer_key.type: code
provenance.author: yacine
provenance.created: 2026-12-25
provenance.method: human_written
provenance.ai_tool: null
provenance.sources: [{"doc": "ch02", "pdf_pages": [16, 17, 18]}]
verification.status: author_checked
verification.author_check: I ran the program and its buggy variant locally and wrote down the captured output.
verification.notes: Program and test were executed locally (torch 2.16.0+cpu, numpy 2.1.3); expected_stdout is the captured stdout, and the buggy variant was run to confirm it fails for the stated reason.

=== user ===
Write a small ELIZA-style chatbot function `eliza(text)`. It keeps an ordered list of regex rules, each with a capture group and a response template; the first rule whose pattern matches wins. Before a captured phrase is inserted into the response, its pronouns are swapped (`my` to `your`, `I` to `you`, and so on). No rule matched must return a generic fallback sentence.

Show the rules, the pronoun swap, and one test that demonstrates two different rules firing.

=== assistant ===
```python
import re

RULES = [
    (r"i am (.*)", "Why do you believe you are {0}?"),
    (r"i feel (.*)", "How long have you felt {0}?"),
    (r"i like (.*)", "What do you like about {0}?"),
    (r"my (.*)", "Tell me more about your {0}."),
    (r"(.*)\?", "What would it mean if that were true?"),
]
SWAP = {"my": "your", "your": "my", "i": "you", "me": "you", "you": "I"}

def reflect(phrase):
    return " ".join(SWAP.get(w, w) for w in phrase.split())

def eliza(text):
    for pattern, template in RULES:
        m = re.search(pattern, text, re.I)
        if m:
            return template.format(reflect(m.group(1)))
    return "Please go on."
```

The two lines that matter: `re.search(pattern, text, re.I)` walks the rules in order and returns on the first hit, which is what makes the rule list a priority list; `SWAP.get(w, w)` maps pronouns to their conversational counterparts and leaves every other word unchanged. The question rule uses `(.*)\?` with a literal escaped question mark, so it only fires on questions.

Test:

```python
print(eliza("I am sad"))
print(eliza("I like my dog"))
```

Output:
```text
Why do you believe you are sad?
What do you like about your dog?
```

The first utterance matches the `i am` rule, the second skips it, matches `i like`, and the captured phrase `my dog` is reflected to `your dog` before insertion.

=== program ===
import re

RULES = [
    (r"i am (.*)", "Why do you believe you are {0}?"),
    (r"i feel (.*)", "How long have you felt {0}?"),
    (r"i like (.*)", "What do you like about {0}?"),
    (r"my (.*)", "Tell me more about your {0}."),
    (r"(.*)\?", "What would it mean if that were true?"),
]
SWAP = {"my": "your", "your": "my", "i": "you", "me": "you", "you": "I"}

def reflect(phrase):
    return " ".join(SWAP.get(w, w) for w in phrase.split())

def eliza(text):
    for pattern, template in RULES:
        m = re.search(pattern, text, re.I)
        if m:
            return template.format(reflect(m.group(1)))
    return "Please go on."

print(eliza("I am sad"))
print(eliza("I like my dog"))

=== expected_stdout ===
Why do you believe you are sad?
What do you like about your dog?

