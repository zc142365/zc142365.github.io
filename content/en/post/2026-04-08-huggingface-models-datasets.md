---
title: "A Comprehensive Summary of My HuggingFace Models and Datasets"
date: 2026-04-08T15:07:12+09:00
draft: false
tags:
  - HuggingFace
  - LLM
  - Quantization
  - EXL2
  - GGUF
  - Dataset
  - FineTuning
categories:
  - AI/ML
---

# From LLM Quantization to Data Distillation: Why I Upload Models and Datasets to HuggingFace

Lately, I've been deeply immersed in running LLMs (Large Language Models) in local environments and fine-tuning them for specific purposes. Moving beyond simply using models made by others, I've found that cleaning data and performing quantization myself offers an incredible amount of learning opportunities.

As I organize the models and datasets accumulating on my HuggingFace account ([Jongsim](https://huggingface.co/Jongsim)), I want to document the thought processes behind my work.

---

## 1. What models have I created?

Looking at the models I've uploaded, they generally fall into two main branches: one based on Llama 3, and the other is the recently trending Qwen series.

### Llama 3 Series
Based on Llama 3, I have the `Llama-3-MAAL-8B-Instruct` model. This is a version tuned for specific purposes, and I've released it in both EXL2 and GPTQ formats. I also uploaded a quantized EXL2 version of the Llama 3 70B model, intended for users with high-end GPUs to test.

### Qwen 3.5 & Heretic Series (Main Focus)
Actually, the most popular models on my account are the `heretic` series based on Qwen 3.5. The `Qwen3.5-35B-A3B-heretic` model is based on the Qwen 3.5 MoE (Mixture of Experts) model.

The reason for names like 'heretic' or 'abliterated' is that I have mitigated the model's 'censorship.' Nowadays, many models strive so hard to be "safe" that their answers become overly textbook-like, or they evade specific questions by saying, "As an AI, it is difficult to answer." To solve this, these series consist of models where I have removed certain components that induce refusal (abliteration) or tuned them to provide more free-flowing answers.

In particular, the `Opus-4.6-Distilled` version is the result of my efforts to transplant reasoning capabilities comparable to Claude 3.5/4.6 Opus.

---

## 2. The World of Quantization: EXL2, GGUF, GPTQ

When creating models, the biggest dilemma is "which format should I distribute in?" The key is walking the tightrope between performance and memory.

### GPTQ (Post-Training Quantization)
This is used in models like `Llama-3-MAAL-8B-Instruct-v0.1-GPTQ`. It is the most popular method when compressing a model to around 4-bit. It is easy to implement and has excellent compatibility with the `transformers` library. However, a downside is that it is difficult to adjust the bit count very precisely.

### GGUF (llama.cpp)
The `Qwen3.5-35B-A3B-heretic-GGUF` models fall into this category. This is the format used by the `llama.cpp` project, and it is unrivaled when running LLMs in CPU or Apple Silicon (M1/M2/M3) environments. It is incredibly memory-efficient and excels at utilizing system RAM when VRAM is insufficient.

### EXL2 (ExLlamaV2)
This is my favorite format. Models like `Qwen2.5-32B-AGI-4.5bpw-exl2` use this format. The biggest advantage of EXL2 is that it allows for **'fine-grained bit-level adjustment.'**

While GPTQ usually snaps to fixed 4-bit increments, EXL2 allows you to set the bit count in decimals, such as 4.2bpw, 4.5bpw, or 4.7bpw. This means if my GPU VRAM is 24GB but the model is 25GB, I can shave it down slightly to 4.7bpw to create a perfect all-in-one setup.

### bpw (bits per weight) and Performance Trade-offs
From my experience, as the bpw decreases, memory usage drops dramatically, but intelligence (Perplexity) also drops.

- **Below 4.0bpw**: The model becomes lightweight, but you can visibly see it becoming "dim-witted" in complex logical reasoning.
- **4.5bpw ~ 5.0bpw**: This is my recommended sweet spot. You can save nearly half the memory with almost no perceptible difference in performance compared to the original model.
- **Above 6.0bpw**: It approaches the original (FP16), but sometimes I wonder if it's worth going that high.

---

## 3. Datasets: Distilling Claude's Intelligence

I have put as much effort into datasets as I have into models. Rather than just scraping internet data, I focused on teaching the "thought process" of high-performance models.

### Claude Opus Reasoning Dataset
The `claude-opus-4.6-reasoning-12k` series is my most intensive project. I extracted and organized the 'Chain of Thought' shown by top-tier models like Claude 3.5/4.6 Opus when they solve problems.

It doesn't just contain the correct answers; it includes the logical flow of "why this conclusion was reached." I divided this into English (`en`) and Korean (`ko`) versions and performed a `filtered` process to ensure high quality.

By training a model with this dataset, the model learns not just to predict the next word, but how to 'think while speaking.' I believe this is the secret behind why the `heretic-Opus-4.6-Distilled` model has achieved high download numbers.

### SFT (Supervised Fine-Tuning) Datasets
The `sft-stage1-reasoning` and `sft-stage2-tools` datasets are used to build the model's fundamentals.
- **Stage 1**: Strengthens logical reasoning capabilities.
- **Stage 2**: Teaches the model how to use external tools (Tool/Function Calling).

Building datasets in these stages is essential for a model to function as an 'agent' rather than just a simple chatbot.

---

## 4. Community Response and the Meaning of Sharing

As a result, the `Qwen3.5-35B-A3B-heretic-GGUF` model has surpassed 800 downloads, and several other models have recorded hundreds of downloads. I feel particularly proud when I receive feedback on the `abliterated` models, such as "the answers are much more straightforward" or "I was frustrated by the censorship, but this is different."

My reasons for creating these models and datasets are clear:
1. **Breaking the limits of local LLMs**: I wanted to achieve top-tier performance on my own computer without expensive cloud APIs.
2. **Proving the value of data**: I wanted to demonstrate directly that good models ultimately come from good data.
3. **Contributing to Open Source**: I hoped that the optimized formats I worked hard to create (like EXL2) would provide practical help to other developers.

---

## 5. Practical Tips (Quick Start)

For those who want to try out my models, here is a simple guide.

### Using EXL2 Models (ExLlamaV2)
To get the best performance from EXL2 models, you must use the `exllamav2` library.

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# Model configuration
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# For the inference loop, referring to the official documentation is most accurate
# https://github.com/turboderp/exllamav2
```

### Using GGUF Models (llama.cpp)
GGUF is convenient because you can run it directly from the terminal.

```bash
# Example execution after building llama.cpp
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Why is the sky blue?" \
       -n 512 --color
```

### Loading Datasets with Transformers
If you want to use my datasets for training, do it like this:

```python
from datasets import load_dataset

# Load Korean reasoning dataset
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")
print(dataset['train'][0]['instruction'])
```

---

## Closing Thoughts

The LLM field changes incredibly fast. Yesterday's cutting-edge model can become today's legacy model. However, the 'intuition' gained from quantizing models and refining data seems to remain constant.

I plan to continue filling my HuggingFace page with more sophisticated datasets and more efficient quantized models. If you encounter any issues or have ideas while using them, please feel free to provide feedback. Happy local LLM exploring!