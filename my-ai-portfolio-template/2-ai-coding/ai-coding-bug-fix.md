# AI Coding – Code, Bugs Found and Fixes

## Project
**GenAI Foundation – Hugging Face Transformers**

This exercise explores three workflows:
1. GPT-2 for text generation.
2. FLAN-T5 for text-to-text generation and question answering.
3. SmolLM2 Instruct for conversational responses.

## 1. Bugs and issues identified

| No. | Original code / issue | Problem | Fix |
|---|---|---|---|
| 1 | `?pipeline` | IPython help syntax; invalid in a standard `.py` file. | Remove it or use `help(pipeline)`. |
| 2 | `chat =` followed by `("role": ...)` | Invalid Python dictionary/list structure. | Put message dictionaries inside a list. |
| 3 | `pipeline pipeline(...)` | The function name is repeated; invalid syntax. | Assign the result to `chat_generator`. |
| 4 | `modle=` | Misspelled keyword argument. | Use `model=`. |
| 5 | `HURingFaceTB/...` | Misspelled model repository identifier. | Use `HuggingFaceTB/SmolLM2-1.7B-Instruct`. |
| 6 | `max new tokens=512` | Keyword argument contains spaces. | Use `max_new_tokens=512`. |
| 7 | Reusing `pipeline` as a variable name | Can hide the imported function. | Use descriptive names such as `text_generator` and `chat_generator`. |

## 2. Corrected Python code

Install the libraries first:

```bash
pip install transformers torch
```

Save this code as `genai_foundation_fixed.py`.

```python
from transformers import pipeline

# 1. GPT-2: Text Generation
text_generator = pipeline(
    task="text-generation",
    model="gpt2"
)

prompt = "What is Artificial Intelligence?"
text_result = text_generator(
    prompt,
    max_new_tokens=50,
    do_sample=True
)

print("\n--- GPT-2 Text Generation ---")
print(text_result[0]["generated_text"])


# 2. FLAN-T5: Question Answering
qa_generator = pipeline(
    task="text2text-generation",
    model="google/flan-t5-base"
)

query = "What is the distance between the Earth and the Moon?"
qa_result = qa_generator(
    query,
    max_new_tokens=50
)

print("\n--- FLAN-T5 Question Answering ---")
print("Question:", query)
print("Answer:", qa_result[0]["generated_text"])


# 3. SmolLM2: Instruction-Based Chat
chat_generator = pipeline(
    task="text-generation",
    model="HuggingFaceTB/SmolLM2-1.7B-Instruct",
    device_map="auto"
)

chat_messages = [
    {
        "role": "system",
        "content": "You are a helpful science assistant."
    },
    {
        "role": "user",
        "content": "Can you explain gravity in simple words?"
    }
]

chat_result = chat_generator(
    chat_messages,
    max_new_tokens=200
)

print("\n--- SmolLM2 Chat Response ---")
generated_messages = chat_result[0]["generated_text"]
print(generated_messages[-1]["content"])
```

## 3. Bug fixing explanation

### Bug 1: Invalid help syntax

**Incorrect**
```python
?pipeline
```

**Correct**
```python
help(pipeline)
```

The question-mark syntax belongs to IPython and is not standard Python syntax.

### Bug 2: Incorrect chat message structure

**Incorrect**
```python
chat =
("role": "system", "content": "You are a helpful science assistant."}
```

**Correct**
```python
chat_messages = [
    {
        "role": "system",
        "content": "You are a helpful science assistant."
    },
    {
        "role": "user",
        "content": "Explain gravity."
    }
]
```

Chat messages are represented as dictionaries containing a role and content, placed in a list.

### Bug 3: Incorrect pipeline declaration

**Incorrect**
```python
pipeline pipeline(task="text-generation", modle="...")
```

**Correct**
```python
chat_generator = pipeline(
    task="text-generation",
    model="HuggingFaceTB/SmolLM2-1.7B-Instruct",
    device_map="auto"
)
```

The corrected code calls the imported function and stores the resulting pipeline in a separate variable.

### Bug 4: Incorrect generation argument

**Incorrect**
```python
max new tokens=512
```

**Correct**
```python
max_new_tokens=512
```

Python keyword argument names cannot contain spaces.

## 4. Testing checklist

Mark a test as passed only after checking its actual output.

| Test ID | Test case | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC01 | Import Transformers pipeline | Import succeeds | To be tested | Pending |
| TC02 | Run GPT-2 generation | Generated text is returned | To be tested | Pending |
| TC03 | Run FLAN-T5 question | An answer is returned | To be tested | Pending |
| TC04 | Create chat message list | Valid message list is created | To be tested | Pending |
| TC05 | Run SmolLM2 chat | Assistant response is returned | To be tested | Pending |

**Testing note:** These are planned checks, not claimed execution results. Model downloads, internet access, installed library versions and available memory can affect execution.

## 5. Conclusion

During the review of my GenAI Foundation code, I identified syntax errors, incorrect parameter names, an incorrect model identifier and an invalid chat message structure.

I corrected these issues and organized the code into three Hugging Face pipeline examples. This exercise helped me understand Python syntax, model loading, text generation, question answering and chat-based AI applications.

The corrected script should be executed in the target environment to confirm that all three models load and generate the expected outputs.
