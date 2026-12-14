---
Lab: 09
Title: Lab 8: Exploring Prompting Techniques with LLMs
Notebook: 09/Lab9_Part1.ipynb
Source_Type: Lab
Version: with_solutions
Visibility: instructor_only
---

# Lab 8: Exploring Prompting Techniques with LLMs

# Lab 8: Exploring Prompting Techniques with LLMs

This lab introduces core prompting techniques for effective use of language models. You'll experiment with different LLMs from Hugging Face, comparing their performance across various prompting strategies.

## Models to Use
Test all exercises with these models:
- `unsloth/gemma-3-4b-it`
- `unsloth/Phi-3-mini-4k-instruct`
- `unsloth/Llama-3.2-3B-Instruct`

## Generation Parameters
Experiment with these parameters in the `generate()` function:

- **`max_new_tokens`**: Maximum number of tokens to generate
- **`temperature`**: Controls randomness (0.2 = deterministic, >1.0 = creative)
- **`top_p`**: Nucleus sampling threshold (0.9 = consider top 90% probability mass)
- **`top_k`**: Limits sampling to top k tokens (50 = sample from top 50 options)
- **`num_beams`**: Number of beams for beam search (higher = better quality, more compute)

---

## Exercise 1: Zero-Shot Prompting with Roles

**Objective:** Understand how zero-shot prompting works and how system roles shape model behavior.

**Background:** Zero-shot prompting provides an instruction without examples. The model relies entirely on its training knowledge. System roles define the assistant's persona and constraints.

### Instructions

1. **Test basic zero-shot prompt:**
   ```python
   messages = [
       {"role": "user", "content": "Explain how gradient descent works."}
   ]
   ```

2. **Introduce system roles and observe changes:**
   ```python
   # Role 1: Expert
   messages = [
       {"role": "system", "content": "You are a university professor of machine learning."},
       {"role": "user", "content": "Explain how gradient descent works."}
   ]
   
   # Role 2: Simplified educator
   messages = [
       {"role": "system", "content": "You are a patient teacher explaining concepts to a 10-year-old."},
       {"role": "user", "content": "Explain how gradient descent works."}
   ]
   
   # Role 3: Concise expert
   messages = [
       {"role": "system", "content": "You are a terse assistant. Answer in under 50 words."},
       {"role": "user", "content": "Explain how gradient descent works."}
   ]
   ```

3. **Vary the user prompt phrasing:**
   - "Explain gradient descent step by step."
   - "Explain gradient descent using an analogy."
   - "What is gradient descent and why is it important?"

4. **Experiment with generation parameters:**
   - Test `temperature` values: 0.2, 0.7, 1.2
   - Adjust `top_p`: 0.8, 0.95
   - Modify `max_new_tokens`: 50, 150, 300

### Analysis Questions

1. How does output change with vs. without a system role?
2. Which models best adhere to role constraints (length limits, simplification)?
3. Does system role placement produce more consistent behavior than embedding persona in the user prompt?
4. How do temperature adjustments affect role adherence?
5. Which model provides the most technically accurate explanation?
6. Do any models hallucinate or provide incorrect information?

---

## Exercise 2: Few-Shot Prompting with Roles

**Objective:** Learn how providing examples improves task performance and how roles structure the interaction.

**Background:** Few-shot prompting includes examples demonstrating the desired task. Using System/User/Assistant roles clarifies instructions and expected outputs.

### Instructions

1. **Create a sentiment classification prompt with roles:**
   ```python
   messages = [
       {"role": "system", "content": "You are a helpful assistant that classifies sentences as Positive or Negative."},
       {"role": "user", "content": "This is awesome!"},
       {"role": "assistant", "content": "Positive"},
       {"role": "user", "content": "This is bad!"},
       {"role": "assistant", "content": "Negative"},
       {"role": "user", "content": "Wow, that movie was rad!"},
       {"role": "assistant", "content": "Positive"},
       {"role": "user", "content": "What a horrible show!"},
       {"role": "assistant", "content": "Negative"},
       {"role": "user", "content": "I am feeling great today!"}
   ]
   ```

2. **Test creative word usage:**
   ```python
   messages = [
       {"role": "system", "content": "You are an expert at creating sentences using invented words based on their definitions."},
       {"role": "user", "content": "A 'whatpu' is a small, furry animal native to Tanzania. Use 'whatpu' in a sentence."},
       {"role": "assistant", "content": "We were traveling in Africa and we saw these very cute whatpus."},
       {"role": "user", "content": "To 'farduddle' means to jump up and down really fast. Use 'farduddle' in a sentence."},
       {"role": "assistant", "content": "When we won the game, we all started to farduddle in celebration."},
       {"role": "user", "content": "A 'glorp' is a type of sticky fruit juice. Use 'glorp' in a sentence."}
   ]
   ```

3. **Test logical reasoning:**
   ```python
   messages = [
       {"role": "system", "content": "You are a logical reasoning assistant. Determine whether statements are True or False. Show your work."},
       {"role": "user", "content": "The odd numbers in this group add up to an even number: 4, 8, 9, 15, 12, 2, 1."},
       {"role": "assistant", "content": "Adding all the odd numbers (9, 15, 1) gives 25. The answer is False."},
       {"role": "user", "content": "The odd numbers in this group add up to an even number: 17, 10, 19, 4, 8, 12, 24."},
       {"role": "assistant", "content": "Adding all the odd numbers (17, 19) gives 36. The answer is True."},
       {"role": "user", "content": "The odd numbers in this group add up to an even number: 3, 5, 8, 12, 2."}
   ]
   ```

4. **Vary the number of examples:**
   - Test with 1, 2, 4, and 6 examples
   - Observe accuracy changes

5. **Experiment with parameters:**
   - `temperature`: 0.1 (deterministic) vs. 0.9 (creative)
   - `num_beams`: 1 vs. 5
   - `top_k`: 10 vs. 50

### Analysis Questions

1. How do roles improve clarity compared to unstructured few-shot prompts?
2. Does example order affect results?
3. Is there an optimal number of examples, or do diminishing returns occur?
4. Which models benefit most from structured few-shot prompts?
5. How do generation parameters affect accuracy vs. diversity?
6. Do smaller models require more examples than larger models?

---

## Exercise 3: Chain-of-Thought Prompting with Roles

**Objective:** Guide models through multi-step reasoning by explicitly requesting intermediate steps.

**Background:** Chain-of-Thought (CoT) prompting encourages the model to show its reasoning process, improving accuracy on complex tasks.

### Instructions

1. **Test without CoT (baseline):**
   ```python
   messages = [
       {"role": "system", "content": "You are a helpful math assistant."},
       {"role": "user", "content": "I went to the market and bought 10 apples. I gave 2 apples to the neighbor and 2 to the repairman. I then went and bought 5 more apples and ate 1. How many apples did I remain with?"}
   ]
   ```

2. **Test with CoT prompting:**
   ```python
   messages = [
       {"role": "system", "content": "You are a helpful math assistant. Always show your step-by-step reasoning."},
       {"role": "user", "content": "I went to the market and bought 10 apples. I gave 2 apples to the neighbor and 2 to the repairman. I then went and bought 5 more apples and ate 1. How many apples did I remain with? Let's think step by step."}
   ]
   ```

3. **Test with few-shot CoT:**
   ```python
   messages = [
       {"role": "system", "content": "You are a logical reasoning assistant. Show your step-by-step thinking."},
       {"role": "user", "content": "If I have 15 candies and give away 6, then buy 8 more, how many do I have?"},
       {"role": "assistant", "content": "Let me work through this step by step:\n1. Start with 15 candies\n2. Give away 6: 15 - 6 = 9 candies\n3. Buy 8 more: 9 + 8 = 17 candies\nFinal answer: 17 candies"},
       {"role": "user", "content": "I went to the market and bought 10 apples. I gave 2 apples to the neighbor and 2 to the repairman. I then went and bought 5 more apples and ate 1. How many apples did I remain with?"}
   ]
   ```

4. **Test on different reasoning tasks:**
   - **Math word problems:** Multi-step arithmetic
   - **Logic puzzles:** "If all roses are flowers and some flowers fade quickly, can we conclude that some roses fade quickly?"
   - **Commonsense reasoning:** "If it's raining outside, should I bring an umbrella?"

5. **Experiment with parameters:**
   - `max_new_tokens`: 100 vs. 300 (does longer generation improve reasoning?)
   - `temperature`: 0.3 (focused) vs. 0.8 (exploratory)

### Analysis Questions

1. Does CoT consistently improve accuracy across models?
2. Which types of tasks benefit most from CoT?
3. Do any models skip reasoning steps or jump to conclusions?
4. How does temperature affect reasoning coherence?
5. Compare zero-shot CoT ("let's think step by step") vs. few-shot CoT with examples.
6. Do larger models show better reasoning than smaller ones?

---

## Exercise 4: Automated Prompt Optimization with Roles

**Objective:** Iteratively refine prompts to improve accuracy and clarity.

**Background:** Small changes in prompt wording can significantly impact model performance. Testing variations helps identify optimal formulations.

### Instructions

1. **Start with a baseline prompt:**
   ```python
   messages = [
       {"role": "system", "content": "You are a math assistant."},
       {"role": "user", "content": "Calculate the sum of the odd numbers in this list: 3, 6, 9, 12, 15."}
   ]
   ```

2. **Create refined variations:**
   ```python
   # Variation 1: More explicit
   messages = [
       {"role": "system", "content": "You are a math assistant. Show your work clearly."},
       {"role": "user", "content": "From this list [3, 6, 9, 12, 15], identify the odd numbers, then calculate their sum."}
   ]
   
   # Variation 2: Step-by-step instruction
   messages = [
       {"role": "system", "content": "You are a math assistant. Follow instructions precisely."},
       {"role": "user", "content": "Given the list [3, 6, 9, 12, 15]:\n1. List all odd numbers\n2. Add them together\n3. State the final sum"}
   ]
   
   # Variation 3: Enhanced system role
   messages = [
       {"role": "system", "content": "You are a precise math assistant. For any list, first filter odd numbers, then sum them. Always show your calculation."},
       {"role": "user", "content": "List: [3, 6, 9, 12, 15]"}
   ]
   ```

3. **Test each variation across all models and record:**
   - Accuracy of results
   - Clarity of explanation
   - Consistency across runs

4. **Design a scoring metric:** For example:
   - Correctness: 40%
   - Shows work: 30%
   - Clarity: 20%
   - Efficiency: 10%

5. **Experiment with parameters for each variation:**
   - `top_p`: 0.9 vs. 0.95
   - `num_beams`: 1 vs. 5

### Analysis Questions

1. Which prompt variation performs best overall?
2. Does explicit step-by-step instruction improve accuracy?
3. Is it better to put constraints in the system role or user prompt?
4. How do different models respond to the same prompt variations?
5. Does your scoring metric correlate with actual usefulness?
6. How do beam search settings affect optimization results?

---

## Exercise 5 (Advanced): Prompt Optimization with Textual Gradients

**Objective:** Simulate the ProTeGi approach to iteratively improve prompts using feedback.

**Background:** ProTeGi (Prompt Optimization with Textual Gradients) treats prompt refinement like gradient descent—using error feedback to guide improvements.

### Instructions

1. **Initial prompt:**
   ```python
   messages = [
       {"role": "system", "content": "You are a sentiment analysis assistant."},
       {"role": "user", "content": "Is this movie review positive or negative? Answer with only 'positive' or 'negative': {review}"}
   ]
   ```

2. **Test on examples and identify errors:**
   - "The movie wasn't bad at all." → Model says: Negative ❌ (Should be Positive)
   - "While the acting was great, the plot made no sense." → Model says: Positive ❌ (Should be Negative)

3. **Generate feedback (gradients):**
   Use a separate LLM call to analyze errors:
   ```python
   feedback_messages = [
       {"role": "system", "content": "You are an expert at analyzing AI mistakes."},
       {"role": "user", "content": "The prompt failed on 'wasn't bad' (negation) and mixed reviews. What improvements would help?"}
   ]
   ```

4. **Create improved prompts based on feedback:**
   ```python
   # Candidate 1
   messages = [
       {"role": "system", "content": "You are a sentiment analysis expert. Consider negations (like 'not bad' = positive) and mixed opinions carefully."},
       {"role": "user", "content": "Analyze the overall sentiment: {review}\nAnswer: positive or negative"}
   ]
   
   # Candidate 2
   messages = [
       {"role": "system", "content": "You are a sentiment analyst. For mixed reviews, determine the dominant sentiment."},
       {"role": "user", "content": "What is the main sentiment in this review? {review}\nFocus on the reviewer's overall impression.\nAnswer: positive or negative"}
   ]
   ```

5. **Test candidates and select the best:**
   - Evaluate on a validation set of 10+ reviews
   - Track accuracy for each candidate
   - Select the top performer

6. **Iterate 2-3 times:**
   - Use the best prompt as the new baseline
   - Identify remaining errors
   - Generate new feedback and candidates
   - Test and select again

7. **Document your final optimized prompt.**

### Analysis Questions

1. How many iterations were needed to reach good performance?
2. What types of feedback led to the biggest improvements?
3. Does this approach find better prompts than manual refinement?
4. How does the final prompt compare to your initial intuition?
5. Which models responded best to the iterative optimization?
6. Could this process be automated with a simple script?

---

## General Tips

- Always use the proper message format with `role` and `content` keys
- Test each prompt variation at least 3 times to check consistency
- Document unexpected behaviors or failures
- Compare models systematically using the same prompts
- Keep generation parameters consistent when comparing prompts
- Use clear system roles to set expectations and constraints

<!-- cell 1 | code -->
```python
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# ============================================================================
# SETUP: Load Models and Tokenizers
# ============================================================================

MODEL_name = "unsloth/gemma-3-4b-it"
    # "unsloth/Phi-3-mini-4k-instruct"
    # "unsloth/Llama-3.2-3B-Instruct"


def load_model_and_tokenizer(model_name):
    """Load a model and its tokenizer with stability fixes."""
    print(f"Loading {model_name}...")

    # Determine the best data type for stability
    # bfloat16 is much more stable than float16 for Llama-3/Gemma models
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=dtype,
        device_map="auto"
    )

    # FIX: Ensure pad token is set (prevents generation errors)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id
    if model.config.pad_token_id is None:
        model.config.pad_token_id = tokenizer.eos_token_id

    return model, tokenizer

def generate_response(model, tokenizer, messages, **gen_params):
    """Generate a response using the chat template format."""

    # Apply chat template
    # We wrap this in a try/except because some models (like older Gemma versions)
    # might reject 'system' roles in the strict template.
    try:
        formatted_prompt = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )
    except Exception as e:
        # Fallback: If system role fails, merge system prompt into first user message
        if messages[0]['role'] == 'system':
            system_content = messages[0]['content']
            # Create a new list without the system message
            new_messages = [{"role": "user", "content": f"System Instruction: {system_content}\n\nUser Query: {messages[1]['content']}"}]
            # Add remaining messages
            new_messages.extend(messages[2:])
            formatted_prompt = tokenizer.apply_chat_template(
                new_messages,
                tokenize=False,
                add_generation_prompt=True
            )
        else:
            raise e

    # Tokenize
    inputs = tokenizer(formatted_prompt, return_tensors="pt").to(model.device)

    # Default generation parameters
    default_params = {
        'max_new_tokens': 200,
        'temperature': 0.7,
        'top_p': 0.9,
        'top_k': 50,
        'num_beams': 1,
        'do_sample': True,
        'pad_token_id': tokenizer.pad_token_id,
        'eos_token_id': tokenizer.eos_token_id
    }
    default_params.update(gen_params)

    # Generate
    with torch.no_grad():
        outputs = model.generate(**inputs, **default_params)

    # Decode only the new tokens
    response = tokenizer.decode(outputs[0][inputs['input_ids'].shape[1]:], skip_special_tokens=True)
    return response.strip()

# Load the first model
model, tokenizer = load_model_and_tokenizer(MODEL_name)
```

**Output:**
```text
Loading unsloth/gemma-3-4b-it...
tokenizer_config.json: 0.00B [00:00, ?B/s]
tokenizer.model:   0%|          | 0.00/4.69M [00:00<?, ?B/s]
tokenizer.json:   0%|          | 0.00/33.4M [00:00<?, ?B/s]
added_tokens.json:   0%|          | 0.00/35.0 [00:00<?, ?B/s]
special_tokens_map.json:   0%|          | 0.00/670 [00:00<?, ?B/s]
chat_template.jinja: 0.00B [00:00, ?B/s]
config.json: 0.00B [00:00, ?B/s]
model.safetensors.index.json: 0.00B [00:00, ?B/s]
Fetching 2 files:   0%|          | 0/2 [00:00<?, ?it/s]
model-00002-of-00002.safetensors:   0%|          | 0.00/3.64G [00:00<?, ?B/s]
model-00001-of-00002.safetensors:   0%|          | 0.00/4.96G [00:00<?, ?B/s]
Loading checkpoint shards:   0%|          | 0/2 [00:00<?, ?it/s]
generation_config.json:   0%|          | 0.00/210 [00:00<?, ?B/s]
```

<!-- cell 2 | code -->
```python
test_case = {
    "name": "Analogy-based",
    "messages": [
        {"role": "system", "content": "You are a creative educator who explains concepts using analogies."},
        {"role": "user", "content": "Explain how gradient descent works using an analogy."}
    ]
}


print(f"Test Case: {test_case['name']}")
response = generate_response(model, tokenizer, test_case['messages'])
print(f"\nResponse:\n{response}\n")

# Optional: Temperature experiment on the last case
print("\nTemperature Experiment:")
for temp in [0.2, 0.7, 1.2]:
    response = generate_response(
        model, tokenizer, test_case['messages'],
        temperature=temp, max_new_tokens=500
    )
    print(f"\nTemp={temp}: {response[:500]}...")
```

**Output:**
```text
Test Case: Analogy-based

Response:
Okay, let’s talk about Gradient Descent! It sounds complicated, but it’s actually a really intuitive idea. Let’s imagine it like this:

**Imagine you're lost in a dense fog, and you're trying to find the bottom of a valley.**

That valley represents your *problem*. Let's say your problem is to find the lowest point in this foggy area – you want to minimize a "cost" (like how wrong your prediction is).

**You're blindfolded.** That’s like our computer trying to find the best settings for something (like how to predict house prices) without knowing exactly what the "right" answer is.

**You can only feel the ground beneath your feet.**  That’s like the data the computer has – it's all the information it’s using to learn.

**You take a step.** You randomly choose a direction and take a step forward. Maybe you go slightly

… (26 more lines)
```