id: team-amani-ext-040
slot: AMA-E40
record_type: extension
task_type: tutoring_dialogue
chapter: 13
lo_ids: ["13.2"]
topic: Agreement, subcategorization, syntactic features
structure: tutoring_dialogue:wrong_method
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: Use subcategorization, not number agreement: split the verbs into classes, VP → V_intr and VP → V_tr NP, with sneeze intransitive.
provenance.author: amani
provenance.created: 2026-12-31
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch13", "pdf_pages": [14, 17, 18, 19, 21]}]
dialogue.student_state: wrong_method
dialogue.misconception: Tries to block *John sneezed the book with number agreement features, although the problem is which complements the verb takes (subcategorization).
dialogue.depends_on_earlier_turn: The tutor's question tests the student's NUM feature from turn 1 on a sentence where the numbers agree, and the last answer checks the verb classes the student wrote in turn 3.
verification.status: author_checked
verification.author_check: Read every step and the final answer against the review list; all numbers were recomputed by script while drafting.
verification.notes: 

# TASK: The student shows work with a wrong idea. Name the idea, ask a question that exposes it, let the student repair the work, then confirm.

=== user ===
my grammar has VP → V and VP → V NP, and it accepts *John sneezed the book. my fix: add NUM features to V and NP, like for this flight vs *these flight. is that ok?

=== assistant ===
You found the right problem: the rule $VP \to V\ NP$ overgenerates, as on the slides. But number features fix a different problem.

Test your fix on *John sneezes the book*. The subject and the verb are both singular, so every number feature matches. Does your grammar now reject it? Is the error in this sentence about singular and plural at all?

=== user ===
no, nothing disagrees, it would still be accepted. the problem is that sneeze cant take an object at all

=== assistant ===
Exactly. Agreement is about features that must match, such as number between *this* and *flight*. This is **subcategorization**: each verb allows only certain complements. *sneeze* takes none, *find* takes an NP, *give* takes two NPs.

The slides suggest grouping the verbs into classes by the VP rules they can use. Rewrite your two VP rules so that *sneeze* and *find* can only use the right one.

=== user ===
VP → V_intr and VP → V_tr NP. V_intr → sneezed, V_tr → found. then sneezed the book has no rule

=== assistant ===
That works. With your classes:

- *John sneezed* is accepted through $VP \to V_{intr}$;
- *John found the book* through $VP \to V_{tr}\ NP$;
- *John sneezed the book* is rejected, because $V_{intr}$ never appears before an NP.

The cost is the one the slides point out: real grammars need hundreds of verb classes, and every class multiplies the rules. That is why grammars with features add a feature such as SUBCAT to the verb instead of new categories, in the same way NUM handles agreement.

**Result:** the fix is subcategorization, $VP \to V_{intr}$ and $VP \to V_{tr}\ NP$ with *sneeze* intransitive, not number features
