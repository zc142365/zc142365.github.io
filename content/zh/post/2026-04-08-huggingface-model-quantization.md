---
title: "在 HuggingFace 上量化 LLM 模型并分享数据集"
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

最近我沉迷于在本地运行 LLM (Large Language Model) 的乐趣中。随着模型规模的增大，VRAM 的压力也随之剧增。为了解决这个问题，我尝试了各种方法，不知不觉间已经在 HuggingFace 上上传了 13 个模型和 8 个数据集。起初只是为了自用，但看到下载量不断上升，感到非常自豪，于是想把我在整理过程中学到的东西也分享给大家。

### 量化格式，该选哪一个？

在上传模型时，我最纠结的就是量化格式。由于每种格式都有非常明显的优缺点，如果只上传一种会很可惜，因此我准备了多个版本，以便用户根据自己的情况进行选择。

首先，**GPTQ** 是最经典的方式。它感觉像是 4bit 量化的标准，稳定性很高，而且可以直接通过 `transformers` 库加载，易用性极佳。**AWQ** 则通过考虑权重的权重重要性来进行量化，其性能（Perplexity）往往比 GPTQ 略好一些。因此，当我希望最大限度地保留模型智能时，会选择 AWQ。

但对于本地用户来说，真正重要的似乎是 **EXL2** 和 **GGUF**。

**EXL2** 是为使用 `exllamav2` 的用户准备的格式，它真的非常出色。最大的优点是可以非常精细地调节 bpw (bits per weight)。根据我的 VRAM 容量，如果我觉得“啊，4.5bpw 应该能塞进去”，就可以精准地使用那个数值。这次在量化 Qwen 系列时，我尝试了 2.55、4.2、4.5、4.7、5.0bpw 这样非常细碎的切分并上传，对于那些想要压榨极限性能、刚好卡在 VRAM 临界点的用户来说会非常有用。

**GGUF** 则是 `llama.cpp` 用户的必备格式。它的最大优势在于即使 GPU VRAM 不足，也可以通过 CPU 和 RAM 混合（Hybrid）的方式运行。对于 MacBook (Apple Silicon) 用户或显卡配置较低的环境，GGUF 实际上是唯一的替代方案。

### 量化模型：Qwen 与 Llama-3

这次工作的核心是 **Qwen 系列**。我将 Qwen2.5-32B、72B 以及最近发布的 Qwen3.5-35B 全部进行了量化并上传。由于 Qwen 模型本身非常聪明，即使经过量化，智能下降的感觉也比预想中要小。特别是当我用合适的 bpw 通过 EXL2 运行 72B 模型时，那种快感……只有亲身体验过才知道。

**Llama-3** 模型也不容忽视。由于 Llama 系列的参考资料非常多，非常适合用来对比量化结果。

此外，我还上传了一些比较特别的东西，即 `heretic/abliterated` 系列。这是通过移除模型“拒绝（refusal）”倾向而得到的模型。大家有没有遇到过这种情况：问 LLM 问题时，它会说“作为 AI 很难回答”或者“出于伦理原因……”来回避问题？这类模型通过数学手段移除了诱发这种拒绝反应的向量，使模型回答得更加坦率、直接。从实用角度来看，对话体验会更加爽快。

### 数据集构建：Distillation 与 SFT

我不只上传了模型，还花了不少心思构建了用于训练的数据集。

我最用心的是 **Distillation 数据集**。我利用 Claude 3.5 Opus（或具备 4.6 级性能）的模型，精细地提取了 reasoning（推理）过程。我制作了包含韩语和英语在内的共 12k 个样本，其中包含了逐步思考的过程，以便让模型学习“如何思考”。我确认过，使用这些数据进行训练后，模型的逻辑能力有了显著提升。

除此之外，我还构建了大规模的 SFT (Supervised Fine-Tuning) 数据集：
- `stage1-reasoning`: 规模为 1.3M 样本，专注于建立模型的基础推理能力。
- `stage2-tools`: 规模为 350k 样本，用于训练模型如何更好地处理外部工具 (Tool calling)。

### 本地运行体验与总结

事实上，所有这些工作的起点，都源于我个人的渴望：“如何才能在我的电脑上流畅地运行这么大的模型？”通过亲自量化并在本地运行，我发现通过 EXL2 调节 bpw 并监控 VRAM 使用量的过程非常有趣。将模型刚好填满我的 GPU 显存，然后看着文本喷涌而出的那一刻，满足感极强。

上传到 HuggingFace 后观察社区反应，看到下载量上升，我真切地感受到自己辛苦制作的数据集或模型正在帮助到别人。特别是很多人在寻找特定 bpw 设置的 EXL2 模型，因此我计划今后发布具有更精细比特设置的模型。

如果有人使用了我上传的模型或数据集，欢迎通过评论或 Issue 提供反馈。祝大家都能享受愉快的本地 LLM 生活！

---

**参考官方文档及使用示例**

**1. ExLlamaV2 使用示例 (加载 EXL2 模型)**
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)
```

**2. llama.cpp 使用示例 (运行 GGUF 模型)**
```bash
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"
```

**3. Transformers 使用示例 (加载 GPTQ/AWQ 模型)**
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")