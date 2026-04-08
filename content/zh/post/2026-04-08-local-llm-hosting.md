---
title: "本地 LLM 托管：使用 llama.cpp 构建专属 AI 服务器"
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

最近在使用 LLM (Large Language Model) 时，我深切体会到 API 费用可能会高得吓人。特别是当大量调用像 GPT-4 这样高性能的模型时，看到每月的账单经常会吓一跳。此外，在处理公司业务或个人项目时，出于安全考虑，有时会不愿将敏感数据发送到外部服务器。有时还需要在没有网络的环境下工作。因此，我决定直接利用自己的计算机资源，在本地运行模型。

我首先选择的工具是 `llama.cpp`。这是在想要在本地运行 LLM 的人群中几乎被视为标准的项目，或许是因为它使用 C/C++ 编写，所以非常轻量且快速。特别是 `llama-server` 这个功能非常有用。运行它后会启动一个本地服务器，令人惊讶的是，它提供了与 OpenAI API 规范兼容的 endpoint。这意味着，只需将原本使用 OpenAI SDK 的代码中的 `base_url` 修改为本地地址，就可以直接使用。

在启动服务器之前，需要准备模型文件，这时我接触到了 `GGUF` 格式。这是 `llama.cpp` 生态系统中使用的一种文件格式，其核心在于量化 (Quantization)。这是一种通过将模型权重压缩到较低比特 (bit) 来减小容量的技术。例如，经过 Q4 (4-bit) 量化的模型容量非常小，占用的内存也很少，但可能会感觉到模型的智能比原版略有下降。相反，Q8 (8-bit) 非常精细，几乎与原版没有差别，但同时也非常消耗 VRAM。通过亲自测试，我发现关键在于如何很好地权衡性能与内存之间的 trade-off。当想要寻求折中方案时，使用像 Q4_K_M 这样的中间阶段量化模型是最合理的。

我这次测试的模型是 Gemma-4-26B。由于模型尺寸相当大，我怀着激动的心情尝试运行，但果然 VRAM 的需求也非常高。即便是经过量化的模型，到了 26B 这个级别，如果没有高规格的 GPU，运行起来也会很吃力。实际运行后，虽然生成回答的速度不是特别快，但看着文字逐个蹦出来的速度，我确信“这个程度是可以投入实际使用的”。

然而，当模型的回答不符合我的预期时，就需要进行 fine-tuning。这时，`Unsloth` 就像救兵一样出现了。它比传统的 Hugging Face 方式训练速度快 2 到 5 倍，并且能减少 70% 的 VRAM 使用量，这一点非常有吸引力。实际使用 Unsloth 进行训练时，我发现即使是在以前会因为内存不足 (OOM) 而崩溃的设置下，训练也能顺利进行。

参考 Unsloth 官方文档提供的参考代码，加载模型并准备训练的过程如下：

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

将这样训练好的模型再次转换为 GGUF 格式并上传到 `llama-server`，一个专属的自定义 LLM 服务器就完成了。

我已经将构建好的本地服务器直接整合到了实际的工作流中。例如，在写完博客文章后，我会运行一个自动进行英文翻译的脚本，因为不用担心 API 费用，所以可以随心所欲地运行，非常方便。我还制作了一个自动化工具，可以将我编写的代码发送给本地服务器进行 code review。由于所有处理都在本地环境中完成，无需担心代码泄露到外部，心理上的安全感也非常强。

起初，构建本地 LLM 让我感到有些茫然，但通过组合 `llama.cpp` 和 `Unsloth` 这样强大的工具，我发现创建专属 AI 环境比想象中要容易得多。展望未来，随着模型变得更加轻量化以及优化技术的进步，即使不依赖云端，我们也能够构建出更强大的个人 AI agent。