---
title: "كمية نماذج LLM ومشاركة مجموعات البيانات على HuggingFace"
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

## نظرة عامة

مع زيادة عدد معاملات (parameters) النماذج اللغوية الكبيرة (Large Language Model, LLM)، تزداد مشكلة استهلاك ذاكرة الفيديو (Video RAM, VRAM) عند إجراء الاستدلال (inference) في البيئات المحلية. ولحل هذه المشكلة، أصبحت تقنية الكمية (Quantization)، التي تقوم بضغط أوزان النموذج إلى بتات (Bits) أقل، ضرورة ملحة. في هذا المقال، سنشرح عملية بناء 13 نموذجاً مكمماً و8 مجموعات بيانات تدريبية تم نشرها على HuggingFace، بالإضافة إلى الخصائص التقنية لكل تنسيق كمية.

## الخصائص التقنية لكل تنسيق كمية

بما أن التنسيق الأمثل يختلف بناءً على بيئة الأجهزة ومحرك الاستدلال الخاص بالمستخدم، فقد قمنا بنشر نماذج باستخدام طرق كمية (Quantization Method) متنوعة.

### GPTQ و AWQ
تعد **GPTQ (Generative Pre-trained Transformer Quantization)** الطريقة القياسية للكمية بـ 4 بت، وهي توفر أداءً مستقراً من خلال الكمية بعد التدريب (Post-Training Quantization, PTQ). وتتميز بسهولة الوصول إليها نظراً لتوافقها العالي مع مكتبة `transformers`.
أما **AWQ (Activation-aware Weight Quantization)**، فهي تقلل من خطأ الكمية من خلال مراعاة أهمية الأوزان. ومن خلال حماية الأوزان المهمة بناءً على قيم التنشيط (Activation)، فإنها تحافظ على مستوى منخفض من الـ Perplexity مقارنة بـ GPTQ، مما يمنع تدهور ذكاء النموذج.

### EXL2 (ExLlamaV2)
تنسيق **EXL2** مخصص للمستخدمين الذين يستخدمون محرك `exllamav2` ، ويتميز بإمكانية التحكم الدقيق جداً في عدد البتات لكل وزن (Bits Per Weight, bpw). يتيح ذلك تحسين النموذج ليتناسب تماماً مع حدود سعة VRAM. على سبيل المثال، عند كمية سلسلة Qwen، نوفر إعدادات بت دقيقة مثل 2.55، 4.2، 4.5، 4.7، 5.0bpw، مما يسمح باستخراج أقصى أداء ضمن الذاكرة المتاحة.

### GGUF (GPT-Generated Unified Format)
تنسيق **GGUF** هو التنسيق الأمثل لمكتبة `llama.cpp`. يتيح هذا التنسيق إمكانية الاستدلال الهجين (Hybrid Inference) الذي يدمج بين المعالج (CPU) وذاكرة النظام (RAM) حتى في البيئات التي تفتقر إلى ذاكرة GPU VRAM كافية. ويظهر كفاءة عالية بشكل خاص في بيئات Mac القائمة على Apple Silicon (مثل M1/M2/M3).

## بناء النماذج المكممة والنماذج الخاصة

### سلسلة Qwen و Llama-3
تم إجراء عملية الكمية على نماذج Qwen2.5-32B، 72B و Qwen3.5-35B. ونظراً لكثافة المعاملات العالية في هذه النماذج، لوحظ تدهور طفيف في الذكاء عند الكمية. أما بالنسبة لنماذج Llama-3، فتُستخدم كمرجع قياسي (benchmark reference) لمقارنة الأداء بين تنسيقات الكمية المختلفة.

### نماذج Abliterated
تم تصميم سلسلة `heretic/abliterated` للتحكم في ميل النموذج للرفض (Refusal tendency). من خلال إزالة ناقل (Vector) معين رياضياً يتسبب في تجنب النموذج للإجابة، تم تنفيذ هذه النماذج لتقليل ظاهرة رفض الإجابات الناتجة عن القيود الأخلاقية أو الشكلية، وإنتاج استجابات أكثر مباشرة.

## استراتيجية بناء مجموعات البيانات

لتعزيز أداء النماذج، قمنا ببناء مجموعات البيانات باستخدام الاستراتيجيتين التاليتين:

### مجموعة بيانات Distillation
هي مجموعة بيانات تم استخراج عمليات الاستدلال (Reasoning Process) منها بدقة باستخدام نماذج عالية الأداء مثل Claude 3.5 Opus. تتكون من 12,000 عينة تشمل اللغتين الكورية والإنجليزية، وهي مُحسّنة لتدريب قدرات الاستدلال المنطقي للنموذج من خلال تضمين عمليات التفكير خطوة بخطوة (Chain-of-Thought, CoT).

### مجموعة بيانات SFT (Supervised Fine-Tuning)
قمنا ببناء مجموعة بيانات SFT ضخمة لتعزيز القدرات الأساسية والوظيفية للنموذج.
- **stage1-reasoning**: تتكون من 1.3M (1.3 مليون) عينة، وتركز على تأمين قدرات الاستدلال المنطقي الأساسية للنموذج.
- **stage2-tools**: تتكون من 350k (350 ألف) عينة، وتُستخدم لتدريب النموذج على استدعاء الأدوات الخارجية (Tool Calling) وتنفيذ الدوال.

## أمثلة على التنفيذ التقني

### 1. تحميل نموذج EXL2 باستخدام ExLlamaV2
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

# تحميل إعدادات EXL2 وإنشاء مثيل النموذج
# مسار النموذج: heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw
config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)

# Input: Config object
# Output: Loaded EXL2 model instance
```

### 2. تشغيل نموذج GGUF باستخدام llama.cpp
```bash
# تشغيل استدلال CLI باستخدام نموذج GGUF
# -m: مسار ملف النموذج، -n: عدد التوكنات المولدة
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"

# Input: Prompt string
# Output: Generated text response via CPU/GPU hybrid inference
```

### 3. تحميل نموذج GPTQ/AWQ باستخدام Transformers
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# إعداد تحميل نموذج GPTQ
model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)

# توزيع النموذج على ذاكرة GPU المتاحة عبر device_map="auto"
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Input: Tokenized text
# Output: Model prediction
```

## الخاتمة

هدف هذا المشروع إلى تحقيق أقصى قدر من كفاءة تشغيل LLM في البيئات المحلية من خلال ضمان تنوع تنسيقات الكمية والجودة العالية لمجموعات البيانات في آن واحد. وبشكل خاص، تساهم ميزة ضبط bpw الدقيقة في EXL2 ومجموعات بيانات Distillation القائمة على نماذج عالية الأداء في رفع أداء النموذج إلى أقصى حد ضمن الموارد المحدودة. نخطط للاستمرار في نشر النماذج من خلال إعدادات بت أكثر تفصيلاً وتحديث مجموعات البيانات الضخمة في المستقبل.