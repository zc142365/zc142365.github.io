---
title: "استضافة LLM محلياً: بناء خادم AI خاص بك باستخدام llama.cpp"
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

## نظرة عامة

عند استخدام LLM عبر API تجاري، تظهر مشكلة ارتفاع Operating Cost بشكل أسي مع زيادة وتيرة الاستدعاءات. بالإضافة إلى ذلك، تبرز قضايا Security عند إرسال البيانات الداخلية للشركات أو المعلومات الشخصية الحساسة إلى خوادم سحابية خارجية، فضلاً عن مشكلات الاعتماد على بيئة الشبكة، وهي تحديات يجب معالجتها.

في هذا المقال، سنشرح كيفية استضافة LLM باستخدام موارد الأجهزة المحلية فقط عبر `llama.cpp`، وعملية Fine-tuning الفعالة باستخدام `Unsloth` وتحويل التنسيق إلى GGUF.

## الهندسة والتقنيات الأساسية

### llama.cpp و llama-server
يعتبر `llama.cpp` محرك استدلال عالي الأداء مكتوب بلغة C/C++، وهو مصمم لتشغيل LLM بكفاءة حتى على الأجهزة ذات المواصفات المنخفضة. وتحديداً، يوفر موديل `llama-server` نقاط نهاية HTTP متوافقة مع معايير OpenAI API. ومن خلال ذلك، يمكنك ربط النموذج المحلي فوراً دون تعديل الكود، بمجرد تغيير معامل `base_url` في التطبيقات التي تستخدم OpenAI SDK إلى عنوان الخادم المحلي.

### تنسيق GGUF والـ Quantization
يتم استخدام تنسيق `GGUF` لإدارة VRAM المحدودة في البيئة المحلية بكفاءة. وتنسيق GGUF هو تنسيق ملفات مُحسَّن لنظام `llama.cpp` البيئي، ويعتمد بشكل أساسي على تقنية Quantization لضغط Weights النموذج إلى عدد Bit أقل.

تتميز مستويات الـ Quantization بما يلي:
- **Q4 (4-bit) Quantization**: يمكن تقليل حجم النموذج واستهلاك الذاكرة بشكل كبير، ولكن قد تنخفض Precision النموذج، مما قد يؤدي إلى تراجع أداء الاستدلال.
- **Q8 (8-bit) Quantization**: يحافظ على أداء النموذج الأصلي إلى أقصى حد، ولكنه يتطلب VRAM عالية.
- **Q4_K_M**: طريقة Quantization متوسطة تحسن الـ Trade-off بين الأداء وكفاءة الذاكرة.

## التنفيذ الأساسي: Fine-tuning باستخدام Unsloth

عندما لا يتمكن النموذج من أداء مهام في مجال معين، يصبح الـ Fine-tuning ضرورياً. في هذه البيئة، نستخدم مكتبة `Unsloth` لتحسين سرعة التدريب. توفر `Unsloth` تقنيات تحسين تزيد من سرعة التدريب بمقدار 2 إلى 5 مرات مقارنة بطرق Hugging Face التقليدية، وتقلل من استخدام VRAM بنسبة 70% تقريباً.

فيما يلي مثال لكود يقوم بتحميل نموذج `Gemma-4-26B` في حالة 4-bit quantization باستخدام `Unsloth` وتطبيق تقنية LoRA (Low-Rank Adaptation) للتحضير للتدريب.

```python
from unsloth import FastLanguageModel
import torch

# 1. Model and Tokenizer Load
# model_name: path to the base model to train
# load_in_4bit: whether to load in 4-bit quantization to save memory
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/gemma-4-26b-bnb-4bit",
    max_seq_length = 2048,
    load_in_4bit = True,
)

# 2. PEFT (Parameter-Efficient Fine-Tuning) Setup
# r: LoRA Rank value
# target_modules: specify the layer modules to apply training to
model = FastLanguageModel.get_peft_model(
    model,
    r = 16,
    target_modules = ["q_proj", "k_proj", "v_proj", "o_proj",
                      "gate_proj", "up_proj", "down_proj",],
    lora_alpha = 16,
    lora_dropout = 0,
    bias = "none",
    use_gradient_checkpointing = "unsloth", # Apply Unsloth-specific checkpointing
    random_state = 3407,
)

# [Input Example] Prepare Dataset and proceed with training
# [Output Example] Generate model with updated weights after training completion
```

بعد اكتمال التدريب، يمكن تحويل (Conversion) النموذج مرة أخرى إلى تنسيق GGUF ونشره عبر `llama-server`.

## الأداء والنتائج

نتائج اختبار الخادم المحلي المبني على نموذج `Gemma-4-26B` هي كما يلي:

1. **كفاءة الذاكرة**: عند التدريب باستخدام 4-bit quantization عبر `Unsloth`، كان من الممكن التدريب بشكل مستقر دون أخطاء OOM (Out Of Memory) التي كانت تحدث في الطرق التقليدية.
2. **سرعة الاستدلال**: نظراً لحجم النموذج (26B parameters)، يتطلب الأمر GPU بمواصفات عالية. ورغم أن سرعة توليد النصوص (Tokens per second) أقل مقارنة بالـ API التجاري، إلا أنها حققت مستوى يسمح بـ Streaming النصوص في الوقت الفعلي.
3. **حالات الاستخدام**:
    - **سكربتات الأتمتة**: تنفيذ مهام ترجمة إنجليزية ضخمة دون قيود التكلفة.
    - **أدوات مراجعة الكود**: معالجة الكود المصدري داخل البيئة المحلية لمنع تسرب البيانات وتعزيز الأمن.

## الخاتمة

إن بناء LLM محلي يجمع بين `llama.cpp` و `Unsloth` هو استراتيجية يمكنها حل تحديين رئيسيين في آن واحد: كفاءة التكلفة وأمن البيانات. ستصبح عملية التغلب على قيود الأجهزة من خلال تقنيات Quantization، والحصول على نموذج مخصص مُحسَّن لأغراض محددة عبر Fine-tuning فعال، عنصراً أساسياً في بناء AI agents للأفراد والشركات.