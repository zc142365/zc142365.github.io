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

# 从 LLM 量化到数据蒸馏：我为什么在 HuggingFace 上发布模型与数据集

最近我沉迷于在本地环境运行 LLM (Large Language Model) 以及针对特定目的进行微调的工作。不仅仅是直接使用别人做好的模型，通过亲自进行数据清洗和量化并进行分享，我发现其中的学问远比想象中要多。

随着我的 HuggingFace 账号 ([Jongsim](https://huggingface.co/Jongsim)) 中模型和数据集的不断积累，我想通过这篇文章记录一下我在这些工作中的思考过程。

---

## 1. 我制作了哪些模型？

纵观我上传的模型，大致可以分为两个流派：一个是基于 Llama 3 的，另一个是近期最热门的 Qwen 系列。

### Llama 3 系列
基于 Llama 3 的模型包括 `Llama-3-MAAL-8B-Instruct`。这是一个针对特定目的进行微调的版本，我分别以 EXL2 和 GPTQ 格式进行了发布。此外，我还将 Llama 3 70B 模型量化为 EXL2 版本上传，旨在让拥有高配 GPU 的用户可以进行测试。

### Qwen 3.5 & Heretic 系列 (核心重点)
事实上，我账号中反响最热烈的是基于 Qwen 3.5 的 `heretic` 系列。其中 `Qwen3.5-35B-A3B-heretic` 模型是以 Qwen 3.5 MoE (Mixture of Experts) 模型为基础的。

这里之所以使用 "heretic" 或 "abliterated" 这样的名称，是因为我缓解了模型的“审查 (Censorship)”问题。现在的模型往往因为过度追求“安全性”而导致回答过于教条化，或者在面对特定问题时以“作为 AI 很难回答”为由进行回避。为了解决这个问题，我通过移除模型权重中诱发特定拒绝反应的成分（abliteration），或者通过微调使其能够给出更自由的回答，从而打造了这一系列模型。

特别是 `Opus-4.6-Distilled` 版本，是我努力尝试将 Claude 3.5/4.6 Opus 级别的推理能力迁移过来的成果。

---

## 2. 量化 (Quantization) 的世界：EXL2, GGUF, GPTQ

在制作模型时，最纠结的问题就是“以哪种格式发布”。在性能与显存之间的权衡是核心所在。

### GPTQ (Post-Training Quantization)
类似于 `Llama-3-MAAL-8B-Instruct-v0.1-GPTQ` 的使用方式。在将模型压缩至 4-bit 左右时最为流行。它实现简单，且与 `transformers` 库的兼容性非常好。但缺点是难以进行非常精细的比特数调节。

### GGUF (llama.cpp)
`Qwen3.5-35B-A3B-heretic-GGUF` 模型就属于这一类。这是 `llama.cpp` 项目使用的格式，在 CPU 或 Apple Silicon (M1/M2/M3) 环境下运行 LLM 时具有统治地位。它的内存效率极高，在 VRAM 不足时调用系统 RAM 的能力非常出色。

### EXL2 (ExLlamaV2)
这是我最钟爱的格式。像 `Qwen2.5-32B-AGI-4.5bpw-exl2` 这样的模型就属于此格式。EXL2 的最大优点是可以进行**“比特级的精细调节”**。

GPTQ 通常是以 4-bit 为单位进行硬性切分，但 EXL2 可以像 4.2bpw、4.5bpw、4.7bpw 这样以小数点为单位设定比特数。这意味着如果我的 GPU VRAM 是 24GB，而模型是 25GB，我可以稍微削减到 4.7bpw，从而实现完美的 All-in-one 配置。

### bpw (bits per weight) 与性能权衡
在实践中我发现，随着 bpw 的降低，显存占用会剧烈下降，但智力 (Perplexity) 也会随之下降。

- **4.0bpw 以下**：模型虽然变轻了，但在复杂的逻辑推理中会明显变得“变笨”。
- **4.5bpw ~ 5.0bpw**：这是我最推荐的甜点区 (Sweet Spot)。与原版模型相比，体感性能差异几乎可以忽略不计，但显存占用却能节省近一半。
- **6.0bpw 以上**：几乎接近原版 (FP16)，但有时会让人觉得是否有必要用到这种程度。

---

## 3. 数据集：蒸馏 (Distillation) Claude 的智能

除了模型，我投入心血最多的就是数据集。我并没有简单地抓取互联网数据，而是专注于学习高性能模型的“思考过程”。

### Claude Opus Reasoning 数据集
`claude-opus-4.6-reasoning-12k` 系列是我投入精力最多的工作。我提取并整理了像 Claude 3.5/4.6 Opus 这样的顶级模型在解题时展现出的“思维链 (Chain of Thought)”过程。

它不仅仅包含标准答案，还包含了“为什么会得出这个结论”的逻辑流。我将其分为英语 (`en`) 和韩语 (`ko`) 版本，并为了提高质量进行了过滤 (`filtered`) 处理。

通过使用这个数据集进行训练，模型学习到的不仅仅是预测下一个词，而是“如何边思考边说话”。我认为这正是 `heretic-Opus-4.6-Distilled` 模型能够获得高下载量的秘诀。

### SFT (Supervised Fine-Tuning) 数据集
`sft-stage1-reasoning` 和 `sft-stage2-tools` 数据集用于夯实模型的基础能力。
- **Stage 1**：强化逻辑推理能力。
- **Stage 2**：让模型学会使用外部工具 (Tool/Function Calling)。

只有构建这种阶段性的数据集，模型才能从简单的聊天机器人进化为能够执行任务的“智能体 (Agent)”。

---

## 4. 社区反馈与分享的意义

结果证明，`Qwen3.5-35B-A3B-heretic-GGUF` 模型的下载量已经超过了 800 次，许多模型也记录了数百次以上的下载。特别是当收到关于 `abliterated` 模型的反馈，如“回答变得更加干脆利落”或“以前因为审查感到很憋屈，这个完全不同”时，我感到非常有成就感。

我制作这些模型和数据集的原因很明确：
1. **突破本地 LLM 的极限**：即使没有昂贵的云端 API，也想在自己的电脑上实现最高水平的性能。
2. **证明数据的价值**：我想亲身证明，好的模型最终源于好的数据。
3. **开源贡献**：希望我辛苦制作的优化格式 (如 EXL2 等) 能为其他开发者提供实质性的帮助。

---

## 5. 实战使用技巧 (Quick Start)

为了方便想要尝试我制作的模型的朋友，我准备了一个简单的指南。

### 使用 EXL2 模型 (ExLlamaV2)
EXL2 模型需要使用 `exllamav2` 库才能发挥最佳性能。

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# 模型配置
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# 推理循环建议参考官方文档以获得最准确的信息
# https://github.com/turboderp/exllamav2
```

### 使用 GGUF 模型 (llama.cpp)
GGUF 可以直接在终端运行，非常方便。

```bash
# llama.cpp 构建后的运行示例
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Why is the sky blue?" \
       -n 512 --color
```

### 使用 Transformers 加载数据集
如果你想使用我制作的数据集进行训练，可以这样做：

```python
from datasets import load_dataset

# 加载韩语推理数据集
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")
print(dataset['train'][0]['instruction'])
```

---

## 结语

LLM 领域变化极快。昨天的最新模型，今天可能就成了旧款。但在量化模型、精炼数据过程中获得的“感官”似乎是不会改变的。

今后，我打算继续用更精细的数据集和更高效的量化模型来充实我的 HuggingFace 页面。如果在使用过程中有任何不便之处或想法，欢迎随时反馈。祝大家享受本地 LLM 生活！