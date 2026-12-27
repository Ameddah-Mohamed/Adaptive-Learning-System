id: team-malak-ext-042
slot: MAL-E42
record_type: extension
task_type: tutoring_dialogue
chapter: 2
lo_ids: ["2.7"]
topic: Normalization: case folding, lemmatization, stemming (Porter), sentence segmentation
structure: tutoring_dialogue:follow_up, case folding then its exception then sentence segmentation
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: case folding helps search, but the folded token alone no longer distinguishes Fed from fed; keeping mid-sentence capitals is one heuristic; periods are ambiguous, so tokenize and classify each period before finding sentence starts
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch02", "pdf_pages": [57, 58, 64]}]
dialogue.student_state: follow_up
dialogue.misconception: 
dialogue.depends_on_earlier_turn: Turn 2 asks about "the second one", the Fed/fed case from answer 1; answer 2 builds the mid-sentence rule from the capitals mentioned in answer 1; turn 3 asks how to find sentence starts for that rule, and answer 3 shows how splitting at every period breaks it.
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples.
verification.notes: 

=== user ===
im making a small search engine over news articles for a project. should i just lowercase everything?

=== assistant ===
For search, usually yes. People type queries in lower case, so if you fold all text to lower case, a query for *election* also finds *Election* at the start of a sentence. This is called case folding.

It has a cost, though. Some words change meaning with their capital letter, mostly in the middle of a sentence: *General Motors* is a company, and the *Fed* (the US central bank) is not the verb *fed*. After case folding, the two look the same.

=== user ===
the second one, fed. if everything is lowercase how would my engine even know which one it is?

=== assistant ===
Not from the word alone: after case folding, both are the token *fed*, so a search for the central bank can also return articles where someone fed a cat. The surrounding words can still help (*the fed raised rates* versus *fed the cat*), but the folded token itself has lost the difference.

One heuristic follows from the mid-sentence point above. A capital at the start of a sentence usually tells you little, because sentences usually start with one, although it can still be a name. So you lower-case only the first word of each sentence and keep the capitals elsewhere. In *Markets rose after the Fed spoke*, *Markets* becomes *markets*, but *Fed* stays *Fed*.

The other side: if your engine compares words exactly, a user who types *fed* no longer matches *Fed*, unless you also handle the query's case. You trade some matches for more precise ones.

=== user ===
ok makes sense. and to find the first word of each sentence i just split the text at every period?

=== assistant ===
That would break the rule we just set up. Periods are ambiguous: besides ending sentences, they appear in abbreviations such as *Dr.* or *Inc.* and in numbers such as *4.3*.

Take *The report by Dr. Smith said the Fed acted.* Splitting at every period gives *The report by Dr.* and *Smith said the Fed acted.* Now *Smith* looks like the first word of a sentence, and our rule turns it into *smith*: you lose a name, exactly the kind of word you wanted to protect.

The usual approach is to tokenize first, then decide for each period whether it belongs to the word or ends the sentence, with rules or a classifier. A list of abbreviations helps with *Dr.* and *Inc.* Question marks and exclamation marks are much less of a problem, because they almost always end a sentence.
