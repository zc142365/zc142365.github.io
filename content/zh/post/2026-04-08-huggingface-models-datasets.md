---
title: "我的 HuggingFace 模型与数据集汇总"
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

# 从 LLM 量化到数据蒸馏：HuggingFace 模型及数据集存档

在本技术博客中，我们将从技术角度整理上传至 HuggingFace (https://huggingface.co/Jongsim) 账号的各种大语言模型 (Large Language Model, LLM) 和数据集的构建目的、Quantization 策略以及数据蒸馏 (Distillation) 流程。

## 1. 模型阵容及架构特性

上传的模型主要分为基于 Llama 3 的模型和 Qwen 系列。每个模型都拥有针对特定目的优化的权重 (Weights)。

### Llama 3 系列
`Llama-3-MAAL-8B-Instruct` 模型是经过微调 (Fine-tuning) 以执行特定任务的模型。为了适应不同的用户环境，我们提供了 GPTQ (Post-Training Quantization) 和 EXL2 (ExLlamaV2) 格式。此外，为了在高规格 GPU (VRAM 80GB 以上) 环境下进行测试，还包含了 Llama 3 70B 模型的 EXL2 版本。

### Qwen 3.5 & Heretic 系列
利用率最高的 `heretic` 系列基于 Qwen 3.5 MoE (Mixture of Experts) 架构。

* **Abliteration (消除拒绝成分) 技术**：为了缓解模型的过度审查 (Censorship)，应用了在权重空间 (Weight Space) 中移除诱发拒绝反应的特定成分的技术。通过这种方式，模型减少了诸如“作为 AI，我难以回答”之类的回避型回答，旨在生成更加自由且直观的回答。
* **Opus-4.6-Distilled**：为了迁移 Claude 3.5/4.6 Opus 模型的推理能力，应用了知识蒸馏 (Knowledge Distillation) 技术的模型。

## 2. 各 Quantization 格式的技术对比

在发布模型时，为了在内存占用 (Memory Footprint) 与推理性能 (Inference Performance) 之间找到平衡点，我们使用了三种主要格式。

### GPTQ (Post-Training Quantization)
与 `transformers` 库的兼容性最高，并针对 4-bit 压缩进行了优化。由于实现方式标准化，可以进行通用使用，但其特点是难以进行精细的比特 (Bit) 数调整。

### GGUF (llama.cpp)
这是 `llama.cpp` 框架使用的格式，在 CPU 推理及 Apple Silicon (M1/M2/M3) 环境下表现出极高的效率。通过内存映射 (Memory Mapping, mmap) 技术，在 VRAM 不足时能够卓越地利用系统 RAM。

### EXL2 (ExLlamaV2)
是在 GPU 环境下可以进行最精细控制的格式。EXL2 的核心在于**比特级的精细调节 (Fractional Bit-rate Control)**。

* **比特精度**：与使用整数单位比特的 GPTQ 不同，EXL2 支持小数点单位的比特 (bits per weight, bpw) 设置，例如 4.2bpw、4.5bpw、4.7bpw。
* **VRAM 优化**：例如，在可用 VRAM 为 24GB 的环境下，如果模型大小为 25GB，可以通过将 bpw 从 4.7 微调至 4.5，实现将模型完全加载到 VRAM 中 (All-in-one loading)。

### 基于 bpw 的性能权衡 (Trade-off) 分析

| bpw 范围 | 内存效率 | 推理性能 (Perplexity) | 推荐用途 |
| :--- | :--- | :--- | :--- |
| **4.0 以下** | 极高 | 性能大幅下降 | 低配设备测试用 |
| **4.5 ~ 5.0** | 高 | 与原版 (FP16) 差异极小 | **最佳甜点位 (Sweet Spot)** |
| **6.0 以上** | 低 | 与原版几乎一致 | 高精度研究及 Benchmark 用 |

## 3. 数据集构建：推理能力的蒸馏 (Distillation)

模型的智能程度与训练数据的质量直接相关。我们不仅是简单地收集文本，更专注于让模型学习高性能模型的思考过程。

### Claude Opus Reasoning 数据集
`claude-opus-4.6-reasoning-12k` 系列是通过提取顶级模型的**思维链 (Chain of Thought, CoT)** 构建而成的。

1. **数据提取**：捕捉 Claude 3.5/4.6 Opus 在解决复杂问题时生成的逻辑流。
2. **语言分离**：独立构建英语 (`en`) 和韩语 (`ko`) 数据集。
3. **过滤 (Filtering)**：经过清洗过程，去除逻辑跳跃或质量较低的数据。

通过该数据集训练的模型，不仅能进行简单的单词预测，还具备了基于逻辑因果关系生成回答的能力。

### SFT (Supervised Fine-Tuning) 分阶段构建
为了强化模型的智能体 (Agent) 功能，我们构建了分阶段的 SFT 数据集。

* **Stage 1 (Reasoning)**：强化逻辑推理及问题解决能力。
* **Stage 2 (Tools)**：学习函数调用 (Function Calling) 及外部工具的使用能力。

## 4. 实战使用指南 (Quick Start)

### EXL2 模型推理 (ExLlamaV2)
使用 `exllamav2` 库加载 EXL2 模型。

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# 加载模型路径及配置
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# 执行推理流程
# 详细实现请参考官方文档 (https://github.com/turboderp/exllamav2)
```

### GGUF 模型运行 (llama.cpp)
可以通过终端环境利用 `llama.cpp` 立即运行。

```bash
# GGUF 模型运行示例
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Explain the concept of quantum entanglement." \
       -n 512 --color
```

**输入输出示例：**
* **Input**: `Explain the concept of quantum entanglement.`
* **Output**: (模型输出逻辑解释)

### 数据集加载 (HuggingFace Datasets)
构建的数据集可以通过 `datasets` 库直接用于训练。

```python
from datasets import load_dataset

# 加载韩语推理数据集
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")

# 查看数据样本
print(f"Instruction: {dataset['train'][0]['instruction']}")
print(f"Response: {dataset['train'][0]['response']}")
```

**输出示例：**
```text
Instruction: [数学问题或逻辑谜题]
Response: [包含思维链 (CoT) 的正确答案]
```

## 5. 结论

为了应对 LLM 技术的发展速度，量化效率化和高质量数据集的构建是必不可少的。本仓库的模型和数据集旨在最大化本地环境下的 LLM 利用率，并高效地部署高性能模型的推理能力。我们将通过持续的更新，分享经过优化的模型架构。