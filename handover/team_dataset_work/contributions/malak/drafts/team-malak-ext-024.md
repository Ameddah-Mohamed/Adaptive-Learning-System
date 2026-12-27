id: team-malak-ext-024
slot: MAL-E24
record_type: extension
task_type: concept_explanation
chapter: 10
lo_ids: ["10.8"]
topic: Harms: hallucination, toxicity, bias, privacy, copyright, misinformation
structure: intuition, then the airline chatbot example and a short tour of the harms
difficulty: beginner
request_style: none
answer_key.type: text
answer_key.value: LLMs can hallucinate false statements, produce toxic or biased text, leak private training data, raise copyright questions and be used for misinformation; the airline chatbot that invented a policy is one example
provenance.author: malak
provenance.created: 2026-12-26
provenance.method: ai_draft_human_edited
provenance.ai_tool: Claude (Anthropic)
provenance.sources: [{"doc": "ch10", "pdf_pages": [62, 63, 64, 65, 66, 67]}]
verification.status: author_checked
verification.author_check: Read every line against the cited slide pages, checked the arithmetic and reran the examples. 
verification.notes: 

=== user ===
What harms can large language models cause? Simple explanation please.

=== assistant ===
An LLM produces text that sounds right, but nothing guarantees that it is true, fair or safe to share. The slides list six kinds of harm.

**One example: hallucination.** Air Canada's customer chatbot told a customer about company policies that did not exist. The airline argued that the chatbot itself was responsible; the court disagreed, and the airline lost the case. A **hallucination** is fluent, confident text that is false.

The six harms in short:

1. **Hallucination:** inventing facts, as above. Retrieval-augmented generation, covered in chapter 14, is one proposed fix.
2. **Toxicity and abuse:** toxic language can appear even when the prompt is completely harmless, along with stereotypes about groups of people.
3. **Bias:** much training data comes from authors in the US and developed countries, and models can amplify biases in their data, such as gender bias or bias against ethnic groups.
4. **Privacy:** someone can extract text from the training data, such as a person's name, phone number and address. This is even more serious when models are trained on sensitive data like health records.
5. **Copyright:** models are trained on copyrighted books, and authors have taken companies like OpenAI to court; the companies say training is fair use.
6. **Misinformation:** malicious people can use LLMs to write misinformation, phishing messages or propaganda.

The first four are about what the model itself outputs; the last two are about how its training data was obtained and how people use it.
