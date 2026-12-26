id: team-malak-ext-025
slot: MAL-E25
record_type: extension
task_type: grounded_answer
chapter: 10
lo_ids: ["10.8"]
topic: Harms: hallucination, toxicity, bias, privacy, copyright, misinformation
structure: two numbered passages, then an answer that applies them to a new case
difficulty: intermediate
request_style: none
answer_key.type: text
answer_key.value: privacy, since models can leak training text such as names and phone numbers and health records are especially sensitive; hallucination, since the deployer can be held responsible as in the airline case; and bias amplified from the training data; the passages do not discuss hospitals directly
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [62, 64, 65]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
### Course material (numbered):
[1] LLMs can hallucinate: they can state false things fluently. An airline's chatbot invented company policies for a customer; the airline argued that the chatbot itself was liable, but the court disagreed and the airline lost the case. Retrieval-augmented generation is one proposed way to reduce hallucination.
[2] LLMs can leak information from their training data: an adversary can extract text such as a person's name, phone number and address. This is even more serious when the model is trained on very sensitive private data such as electronic health records. LLMs can also amplify demographic biases in their training data, such as gender bias or bias against ethnic groups.

### Student question:
A hospital wants to train an LLM on its patients' records so that it can answer doctors' questions. Which harms should they worry about?

=== assistant ===
The passages don't discuss hospitals directly, but three of the harms they describe apply to this plan.

**1. Privacy, the most serious one here.** An adversary can extract training text from an LLM, such as names, phone numbers and addresses [2], and [2] names electronic health records as a case where this is even more serious. A model trained on patient records could therefore reveal details about real patients.

**2. Hallucination.** The model may give a doctor a fluent but false answer [1]. The airline case suggests that the organisation using the chatbot can be held responsible for what it says: the court did not accept that the chatbot itself was liable [1]. Whether the same reasoning would apply to a hospital is not something the passages say. Retrieval-augmented generation is mentioned as one way to reduce hallucination [1].

**3. Bias.** If some groups of patients are under-represented or described differently in the records, the model may amplify those differences [2], for example by gender or ethnic group.

In short: privacy first, then hallucination and bias. The passages name these risks but do not say how much protection is enough, so the hospital would need more than these passages to decide.
