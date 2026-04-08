---
title: "Quantizing LLM Models and Sharing Datasets on HuggingFace"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - HuggingFace
  - LLM
  - Quantization
  - EXL2
  - GGUF
  - GPTQ
  - Dataset
categories:
  - AI/ML
---

## Overview

As the parameter counts of Large Language Models (LLMs) continue to grow, the issue of VRAM (Video RAM) consumption for local inference is becoming increasingly severe. To address this, quantization techniques—which compress model weights into lower bit depths—have become essential. In this post, I will explain the process of building 13 types of quantized models and 8 types of training datasets deployed on HuggingFace, as well as the technical characteristics of each quantization format.

## Technical Characteristics by Quantization Format

Since the optimal format varies depending on the user's hardware environment and inference engine, I have deployed models using various quantization methods.

### GPTQ and AWQ
**GPTQ (Generative Pre-trained Transformer Quantization)** is a standard method for 4-bit quantization, providing stable performance through Post-Training Quantization (PTQ). It offers excellent accessibility due to its high compatibility with the `transformers` library.
**AWQ (Activation-aware Weight Quantization)** minimizes quantization error by considering the importance of weights. By protecting critical weights based on activation values, it maintains lower perplexity compared to GPTQ and prevents degradation in model intelligence.

### EXL2 (ExLlamaV2)
**EXL2** is a format designed for users of the `exllamav2` engine, characterized by its ability to adjust Bits Per Weight (bpw) with extreme precision. This allows users to optimize models according to their specific VRAM limits. For example, when quantizing the Qwen series, I provide fine-grained bit settings such as 2.55, 4.2, 4.5, 4.7, and 5.0 bpw, allowing users to derive maximum performance within their available memory.

### GGUF (GPT-Generated Unified Format)
**GGUF** is a format optimized for the `llama.cpp` library. It enables hybrid inference, utilizing a mix of CPU and system RAM (RAM) even in environments where GPU VRAM is insufficient. It is particularly efficient in Mac environments based on Apple Silicon (M1/M2/M3, etc.).

## Quantized Models and Special Models

### Qwen and Llama-3 Series
Quantization was performed on the Qwen2.5-32B, 72B, and Qwen3.5-35B models. Because these models possess high parameter density, the intelligence degradation observed during quantization was relatively minimal. The Llama-3 models serve as a benchmark reference for comparing performance across different quantization formats.

### Abliterated Models
The `heretic/abliterated` series is designed to control the model's refusal tendency. By mathematically removing specific vectors that cause the model to evade answers, these models are implemented to reduce refusal caused by ethical or formal constraints and generate more intuitive responses.

## Dataset Construction Strategy

To enhance model performance, I constructed datasets using the following two strategies:

### Distillation Dataset
This dataset was created by extracting sophisticated reasoning processes from high-performance models like Claude 3.5 Opus. It consists of a total of 12,000 samples, including both Korean and English, and is optimized to train the model's logical reasoning capabilities by including Chain-of-Thought (CoT) steps.

### SFT (Supervised Fine-Tuning) Dataset
A large-scale SFT dataset was built to strengthen the model's foundational abilities and functional execution capabilities.
- **stage1-reasoning**: Consists of 1.3M samples, focusing on securing the model's basic logical reasoning abilities.
- **stage2-tools**: Consists of 350k samples, used for training tool calling and function execution capabilities.

## Technical Implementation Examples

### 1. Loading an EXL2 model using ExLlamaV2
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

# Load EXL2 config and create model instance
# Model path: heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw
config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)

# Input: Config object
# Output: Loaded EXL2 model instance
```

### 2. Running a GGUF model using llama.cpp
```bash
# Run CLI inference using a GGUF model
# -m: model file path, -n: number of tokens to generate
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"

# Input: Prompt string
# Output: Generated text response via CPU/GPU hybrid inference
```

### 3. Loading a GPTQ/AWQ model using Transformers
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# GPTQ model loading setup
model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)

# Distribute model across available GPU memory via device_map="auto"
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Input: Tokenized text
# Output: Model prediction
```

## Conclusion

This project aimed to maximize the efficiency of running LLMs in local environments by simultaneously ensuring a variety of quantization formats and high-quality datasets. In particular, the fine-grained bpw adjustment of EXL2 and the high-performance model-based Distillation datasets contribute to pushing model performance to its limit within limited resources. Moving forward, I plan to continue model deployment through even more granular bit settings and large-scale dataset updates.