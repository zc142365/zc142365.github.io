---
title: "Hosting Local LLMs: Building Your Own AI Server with llama.cpp"
date: 2026-04-08T14:37:42+09:00
draft: false
tags:
  - LLM
  - llama.cpp
  - Gemma
  - GGUF
  - AI
categories:
  - AI/ML
---

Lately, when using LLMs (Large Language Models), I've realized that API costs can get surprisingly intimidating. Especially when making massive calls to high-performance models like GPT-4, the monthly bill can often be a shock. Furthermore, when working on company tasks or personal projects, there are times when I'm hesitant to send sensitive data to external servers due to security concerns. There are also situations where I need to work in environments without internet access. So, I decided to use my own computer resources to run models locally.

The first tool I chose was `llama.cpp`. It is a project that has become almost a standard among people trying to run LLMs locally; perhaps because it is written in C/C++, it is incredibly lightweight and fast. In particular, the `llama-server` feature was extremely useful. When you run it, a local server starts up, and surprisingly, it provides endpoints compatible with the OpenAI API specification. This means that if you were previously using the OpenAI SDK, you can keep using your existing code just by changing the `base_url` to your local address.

Before spinning up the server, you need to prepare the model file, which is when I encountered the `GGUF` format. This is the file format used in the `llama.cpp` ecosystem, and the core concept lies in Quantization. This is a technique that reduces file size by compressing model weights into lower bits. For example, a model quantized to Q4 (4-bit) has a very small footprint and consumes little memory, but you might feel that the model's intelligence is slightly lower than the original. Conversely, Q8 (8-bit) is precise enough to be almost indistinguishable from the original, but it consumes much more VRAM. Based on my testing, the key is finding the right trade-off between performance and memory. When I wanted a reasonable compromise, using intermediate quantization models like Q4_K_M was the most sensible approach.

The model I tested this time was Gemma-4-26B. Since the model size was quite large, I ran it with high expectations, but as expected, the VRAM requirements were no joke. Even with a quantized model, a 26B parameter model is difficult to run without a high-end GPU. In practice, while the token generation speed wasn't lightning-fast, seeing the text stream out character by character gave me the confidence that "this is actually usable for real-world tasks."

However, when the model didn't respond exactly as intended, fine-tuning became necessary. This is where `Unsloth` stepped in like a relief pitcher. It was incredibly attractive because it is 2–5 times faster than the traditional Hugging Face method and reduces VRAM usage by 70%. When I actually performed training using Unsloth, I confirmed that training proceeded smoothly even with settings that previously would have crashed due to Out Of Memory (OOM) errors.

The process of loading the model and preparing for training, following the reference code provided in the official Unsloth documentation, was as follows:

```python
from unsloth import FastLanguageModel
import torch

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/gemma-4-26b-bnb-4bit",
    max_seq_length = 2048,
    load_in_4bit = True,
)

model = FastLanguageModel.get_peft_model(
    model,
    r = 16,
    target_modules = ["q_proj", "k_proj", "v_proj", "o_proj",
                      "gate_proj", "up_proj", "down_proj",],
    lora_alpha = 16,
    lora_dropout = 0,
    bias = "none",
    use_gradient_checkpointing = "unsloth",
    random_state = 3407,
)
```

Once you convert the trained model back into GGUF format and load it into `llama-server`, your own custom LLM server is complete.

I am now integrating this local server directly into my actual workflow. For example, after writing a blog post, I run a script that automatically performs English translation; it's incredibly convenient because I can run it as much as I want without worrying about API costs. I also built an automation tool that sends the code I've written to the local server for code reviews. Since everything is processed within my local environment, there is a great sense of psychological security regarding data leakage.

At first, building a local LLM felt overwhelming, but by combining powerful tools like `llama.cpp` and `Unsloth`, I was able to create my own AI environment much more easily than expected. As models become lighter and optimization technologies advance, I believe we will be able to build even more powerful personal AI agents without having to rely on the cloud.