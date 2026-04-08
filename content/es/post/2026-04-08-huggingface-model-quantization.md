---
title: "Cuantización de modelos LLM y compartir datasets en HuggingFace"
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

## Resumen

A medida que el número de parámetros de los Large Language Models (LLM) aumenta, el problema del consumo de memoria de video (VRAM) para la inferencia en entornos locales se vuelve más crítico. Para solucionar esto, es esencial aplicar técnicas de Quantization que compriman los pesos del modelo a un menor número de bits. En este artículo, explicamos el proceso de construcción de 13 modelos cuantizados y 8 datasets de entrenamiento publicados en HuggingFace, así como las características técnicas de cada formato de cuantización.

## Características técnicas por formato de cuantización

Dado que el formato óptimo varía según el hardware del usuario y el motor de inferencia, distribuimos los modelos aplicando diversos métodos de Quantization.

### GPTQ y AWQ
**GPTQ (Generative Pre-trained Transformer Quantization)** es un método estándar para la cuantización de 4 bits que ofrece un rendimiento estable mediante Post-Training Quantization (PTQ). Tiene una excelente accesibilidad debido a su alta compatibilidad con la librería `transformers`.
**AWQ (Activation-aware Weight Quantization)** minimiza el error de cuantización considerando la importancia de los pesos. Al proteger los pesos críticos basados en los valores de activación (Activation), mantiene una Perplexity más baja en comparación con GPTQ, evitando la degradación de la inteligencia del modelo.

### EXL2 (ExLlamaV2)
**EXL2** es un formato diseñado para usuarios que utilizan el motor `exllamav2`, cuya característica principal es la capacidad de ajustar con gran precisión los bits por peso (Bits Per Weight, bpw). Esto permite optimizar el modelo según el límite de capacidad de la VRAM. Por ejemplo, al cuantizar la serie Qwen, se ofrecen configuraciones de bits en unidades finas como 2.55, 4.2, 4.5, 4.7 o 5.0 bpw, permitiendo extraer el máximo rendimiento dentro de la memoria disponible.

### GGUF (GPT-Generated Unified Format)
**GGUF** es un formato optimizado para la librería `llama.cpp`. Permite realizar una inferencia híbrida (Hybrid Inference) utilizando una combinación de CPU y memoria del sistema (RAM) incluso en entornos con poca VRAM de GPU. Es especialmente eficiente en entornos Mac basados en Apple Silicon (M1/M2/M3, etc.).

## Construcción de modelos cuantizados y modelos especiales

### Series Qwen y Llama-3
Se realizó la cuantización de los modelos Qwen2.5-32B, 72B y Qwen3.5-35B. Debido a que estos modelos poseen una alta densidad de parámetros, la degradación de la inteligencia observada durante la cuantización fue relativamente baja. En el caso de los modelos Llama-3, se utilizan como referencia de benchmark para comparar el rendimiento entre los distintos formatos de cuantización.

### Modelos Abliterated
La serie `heretic/abliterated` ha sido diseñada para controlar la tendencia de rechazo (Refusal tendency) del modelo. Al eliminar matemáticamente ciertos vectores (Vector) que causan que el modelo evite responder, se logra reducir el fenómeno de rechazo de respuestas debido a restricciones éticas o formales, permitiendo generar respuestas más intuitivas.

## Estrategia de construcción de datasets

Para elevar el rendimiento del modelo, hemos construido los datasets siguiendo estas dos estrategias:

### Dataset de Distillation
Es un dataset que utiliza modelos de alto rendimiento, como Claude 3.5 Opus, para extraer de manera sofisticada el proceso de razonamiento (Reasoning Process). Consta de un total de 12,000 muestras que incluyen tanto coreano como inglés, y está optimizado para entrenar la capacidad de razonamiento lógico del modelo mediante procesos de pensamiento paso a paso (Chain-of-Thought, CoT).

### Dataset de SFT (Supervised Fine-Tuning)
Hemos construido un dataset de SFT a gran escala para fortalecer las capacidades básicas y funcionales del modelo.
- **stage1-reasoning**: Compuesto por 1.3M (1.3 millones) de muestras, se enfoca en asegurar las capacidades fundamentales de razonamiento lógico del modelo.
- **stage2-tools**: Compuesto por 350k (350 mil) muestras, se utiliza para entrenar la capacidad de ejecución de funciones y Tool Calling (llamada a herramientas externas).

## Ejemplos de implementación técnica

### 1. Carga de un modelo EXL2 usando ExLlamaV2
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

# Carga de la configuración EXL2 y creación de la instancia del modelo
# Ruta del modelo: heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw
config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)

# Input: Config object
# Output: Loaded EXL2 model instance
```

### 2. Ejecución de un modelo GGUF usando llama.cpp
```bash
# Ejecución de inferencia por CLI usando un modelo GGUF
# -m: ruta del archivo del modelo, -n: número de tokens a generar
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"

# Input: Prompt string
# Output: Generated text response via CPU/GPU hybrid inference
```

### 3. Carga de un modelo GPTQ/AWQ usando Transformers
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# Configuración de carga del modelo GPTQ
model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)

# Distribución del modelo en la VRAM de GPU disponible mediante device_map="auto"
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Input: Tokenized text
# Output: Model prediction
```

## Conclusión

Este proyecto tiene como objetivo maximizar la eficiencia de la ejecución de LLM en entornos locales, asegurando simultáneamente la diversidad de los formatos de cuantización y la calidad de los datasets. En particular, la función de ajuste detallado de bpw de EXL2 y los datasets de Distillation basados en modelos de alto rendimiento contribuyen a extraer el máximo rendimiento del modelo dentro de recursos limitados. En el futuro, planeamos continuar con la distribución de modelos mediante configuraciones de bits más granulares y actualizaciones de datasets a gran escala.