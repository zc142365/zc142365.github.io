---
title: "在 HuggingFace 上量化 LLM 模型并分享数据集"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - HuggingFace
  - LLM
  - 量化
  - EXL2
  - GGUF
  - GPTQ
  - 数据集
categories:
  - AI/ML
---

## 概述

随着大语言模型 (Large Language Model, LLM) 参数量的增加，本地环境推理时的显存 (Video RAM, VRAM) 占用问题日益严重。为了解决这一问题，通过低比特 (Bit) 压缩模型权重的量化 (Quantization) 技术变得必不可少。本文将介绍发布在 HuggingFace 上的 13 种量化模型和 8 种训练数据集的构建过程，并阐述各量化格式的技术特性。

## 各量化格式的技术特性

由于最佳格式取决于用户的硬件环境和推理引擎，我们采用了多种量化方式 (Quantization Method) 进行发布。

### GPTQ 与 AWQ
**GPTQ (Generative Pre-trained Transformer Quantization)** 是 4-bit 量化的标准方式，通过训练后量化 (Post-Training Quantization, PTQ) 提供稳定的性能。它与 `transformers` 库具有极高的兼容性，易于使用。
**AWQ (Activation-aware Weight Quantization)** 通过考虑权重的权重重要性来最小化量化误差。它基于激活值 (Activation) 来保护重要权重，从而在保持比 GPTQ 更低的困惑度 (Perplexity) 的同时，防止模型智能下降。

### EXL2 (ExLlamaV2)
**EXL2** 是为使用 `exllamav2` 引擎的用户设计的格式，其特点是可以非常精细地调节每权重比特数 (Bits Per Weight, bpw)。用户可以根据 VRAM 容量限制来优化模型。例如，在对 Qwen 系列进行量化时，我们提供了 2.55、4.2、4.5、4.7、5.0bpw 等微小单位的比特设置，旨在让用户在可用内存范围内发挥最大性能。

### GGUF (GPT-Generated Unified Format)
**GGUF** 是针对 `llama.cpp` 库优化的格式。即使在 GPU VRAM 不足的环境下，也可以通过结合使用 CPU 和系统内存 (RAM) 进行混合推理 (Hybrid Inference)。特别是在基于 Apple Silicon (M1/M2/M3 等) 的 Mac 环境中表现出极高的效率。

## 量化模型构建与特殊模型

### Qwen 与 Llama-3 系列
我们对 Qwen2.5-32B、72B 以及 Qwen3.5-35B 模型进行了量化。由于这些模型具有较高的参数密度，在量化时观察到的智能下降相对较少。对于 Llama-3 模型，则将其作为不同量化格式之间性能比较的基准参考 (Benchmark Reference)。

### Abliterated 模型
`heretic/abliterated` 系列旨在控制模型的拒绝倾向 (Refusal tendency)。通过数学手段消除模型在回避回答时产生的特定向量 (Vector)，从而减少因伦理或形式限制导致的拒绝回答现象，实现更直观的响应生成。

## 数据集构建策略

为了提升模型性能，我们采用了以下两种策略来构建数据集。

### Distillation 数据集
该数据集利用 Claude 3.5 Opus 等高性能模型精细提取推理过程 (Reasoning Process) 而成。包含韩语和英语在内的共计 12,000 个样本，并包含思维链 (Chain-of-Thought, CoT)，旨在优化模型的逻辑推理能力训练。

### SFT (Supervised Fine-Tuning) 数据集
为了增强模型的基础能力和功能执行能力，我们构建了大规模 SFT 数据集。
- **stage1-reasoning**: 由 1.3M (130 万) 个样本组成，专注于确保模型的基础逻辑推理能力。
- **stage2-tools**: 由 350k (35 万) 个样本组成，用于训练外部工具调用 (Tool Calling) 和函数执行能力。

## 技术实现示例

### 1. 使用 ExLlamaV2 加载 EXL2 模型
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

# EXL2 설정 로드 및 모델 인스턴스 생성
# 모델 경로: heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw
config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)

# Input: Config object
# Output: Loaded EXL2 model instance
```

### 2. 使用 llama.cpp 运行 GGUF 模型
```bash
# GGUF 모델을 이용한 CLI 추론 실행
# -m: 모델 파일 경로, -n: 생성 토큰 수
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"

# Input: Prompt string
# Output: Generated text response via CPU/GPU hybrid inference
```

### 3. 使用 Transformers 加载 GPTQ/AWQ 模型
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# GPTQ 모델 로드 설정
model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)

# device_map="auto"를 통해 가용 GPU 메모리에 모델 분산 배치
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Input: Tokenized text
# Output: Model prediction
```

## 结语

本项目旨在通过同时确保量化格式的多样性和数据集的高质量，来最大化本地环境下的 LLM 运行效率。特别是 EXL2 的精细 bpw 调节功能和基于高性能模型的 Distillation 数据集，有助于在有限的资源内将模型性能发挥到极致。未来，我们将通过更细化的比特设置和大规模数据集更新，持续进行模型发布。