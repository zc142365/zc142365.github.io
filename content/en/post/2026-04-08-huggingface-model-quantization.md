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

Lately, I've been deeply immersed in the fun of running LLMs (Large Language Models) locally. As models get larger, VRAM pressure becomes intense. While tinkering with various ways to solve this, I somehow ended up uploading 13 models and 8 datasets to HuggingFace. At first, I just made them for my own use, but seeing the download counts rise has been incredibly rewarding. I decided to write this post to share some of the things I learned while organizing everything.

### Which Quantization Format Should You Use?

The biggest dilemma when uploading models was choosing the quantization format. Since each format has distinct pros and cons, I prepared multiple versions so users can choose what fits their situation.

First, **GPTQ** is the most classic method. It feels like the standard for 4-bit quantization, offering high stability and great accessibility since it can be loaded directly via the `transformers` library. **AWQ** tends to yield slightly better performance (Perplexity) than GPTQ because it quantizes weights while considering their importance. I chose this when I wanted to preserve as much of the model's intelligence as possible.

However, for local users, I believe **EXL2** and **GGUF** are the real game-changers.

**EXL2** is a format for users of `exllamav2`, and it is truly impressive. Its biggest advantage is the ability to adjust the bpw (bits per weight) very finely. If you think, "Ah, I can fit up to 4.5bpw in my VRAM," you can use exactly that much. When I quantized the Qwen series this time, I uploaded them in very small increments—2.55, 4.2, 4.5, 4.7, 5.0bpw—which I think will be useful for users trying to squeeze out maximum performance right at the edge of their VRAM limits.

**GGUF** is an essential format for `llama.cpp` users. Its greatest strength is the ability to run a hybrid setup using both CPU and RAM if GPU VRAM is insufficient. For MacBook (Apple Silicon) users or those in environments with weaker graphics cards, GGUF is practically the only viable alternative.

### The Quantized Models: Qwen and Llama-3

The main focus of this project was the **Qwen series**. I quantized and uploaded everything from Qwen2.5-32B and 72B to the recently released Qwen3.5-35B. Because the Qwen models themselves are so smart, the intelligence degradation felt surprisingly minimal even after quantization. The satisfaction of running the 72B model with an optimized bpw via EXL2... you have to try it yourself to understand.

**Llama-3** models were also a must. Since there are so many references for the Llama series, it's great for comparing quantization results.

I also uploaded something a bit unique: the `heretic/abliterated` series. These are models where the "refusal" tendency has been removed. You know how sometimes when you ask an LLM a question, it evades the answer by saying things like "As an AI, it is difficult to answer..." or "For ethical reasons..."? These models mathematically remove the vectors that trigger those refusal responses, allowing them to answer more honestly and directly. From a practical standpoint, the conversation feels much more fluid.

### Building Datasets: Distillation and SFT

I didn't just upload models; I also put a lot of effort into creating training datasets.

The one I focused on most was the **Distillation dataset**. Using a Claude 3.5 Opus (or 4.6-level performance) model, I extracted highly sophisticated reasoning processes. I created a total of 12k samples mixing Korean and English, including step-by-step thought processes so the model can learn "how to think." I confirmed that training with this data significantly improves the model's logical reasoning.

In addition, I built large-scale SFT (Supervised Fine-Tuning) datasets:
- `stage1-reasoning`: A scale of 1.3M samples, focused on establishing the model's foundational reasoning abilities.
- `stage2-tools`: 350k samples, intended to train the model on how well it handles external tools (Tool calling).

### Reflections on the Local Experience and Closing

In truth, all of this started from a personal craving: "How can I run these massive models comfortably on my own computer?" After quantizing them myself and running them locally, the process of monitoring VRAM usage while adjusting bpw with EXL2 is quite fun. There is a huge sense of satisfaction when you load a model that perfectly fills your GPU memory and watch the text pour out.

Since uploading to HuggingFace, I've been watching the community response. Seeing the download counts rise makes me realize that the datasets and models I worked hard on are actually helping someone. Since many people seem to be looking for EXL2 models with specific bpw settings, I plan to distribute models with even finer bit settings in the future.

If you have used any of my models or datasets, please leave feedback via comments or Issues. Enjoy your local LLM life!

---

**Reference Official Documentation and Usage Examples**

**1. ExLlamaV2 Usage Example (Loading EXL2 Model)**
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)
```

**2. llama.cpp Usage Example (Running GGUF Model)**
```bash
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"
```

**3. Transformers Usage Example (Loading GPTQ/AWQ Model)**
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")