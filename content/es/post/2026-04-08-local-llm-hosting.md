---
title: "Hosting Local de LLM: Construyendo tu propio servidor de IA con llama.cpp"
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

## Descripción general

Al utilizar Large Language Models (LLM) mediante API comerciales, surge el problema de que los Operating Cost aumentan exponencialmente a medida que crece la frecuencia de las llamadas. Además, los problemas de Security al transferir datos internos de la empresa o información personal sensible a servidores en la nube externos, junto con la dependencia del entorno de red, son desafíos que deben abordarse.

En este artículo, describiremos cómo alojar un LLM utilizando únicamente recursos de hardware local mediante `llama.cpp`, así como el proceso de Fine-tuning eficiente con `Unsloth` y la conversión al formato GGUF.

## Arquitectura y tecnologías clave

### llama.cpp y llama-server
`llama.cpp` es un motor de inferencia de alto rendimiento escrito en C/C++, diseñado para ejecutar LLM de manera eficiente incluso en hardware de bajos recursos. Especialmente, el módulo `llama-server` proporciona un endpoint HTTP compatible con la especificación de la OpenAI API. Esto permite integrar un modelo local de inmediato sin modificar el código, simplemente cambiando el parámetro `base_url` de las aplicaciones que utilizan el SDK de OpenAI a la dirección del servidor local.

### Formato GGUF y Quantization
Para gestionar eficientemente la VRAM limitada en entornos locales, se utiliza el formato `GGUF`. GGUF es un formato de archivo optimizado para el ecosistema de `llama.cpp`, cuyo núcleo es la tecnología de Quantization, que comprime los Weights del modelo a menos Bit.

Las características según el nivel de Quantization son las siguientes:
- **Quantization Q4 (4-bit)**: Puede reducir drásticamente la capacidad del modelo y el uso de memoria, pero la Precision del modelo puede disminuir, lo que podría degradar el rendimiento de la inferencia.
- **Quantization Q8 (8-bit)**: Mantiene al máximo el rendimiento del modelo original, pero tiene altos requisitos de VRAM.
- **Q4_K_M**: Es un método de Quantization intermedio que optimiza el Trade-off entre rendimiento y eficiencia de memoria.

## Implementación principal: Fine-tuning con Unsloth

Si el modelo no puede realizar tareas de un dominio específico, el Fine-tuning es esencial. En este entorno, utilizamos la librería `Unsloth` para optimizar la velocidad de entrenamiento. `Unsloth` ofrece tecnologías de optimización que mejoran la velocidad de entrenamiento de 2 a 5 veces en comparación con el método tradicional de Hugging Face y reducen el uso de VRAM en aproximadamente un 70%.

A continuación, se presenta un ejemplo de código para cargar el modelo `Gemma-4-26B` en estado de cuantización de 4 bits utilizando `Unsloth` y preparar el entrenamiento aplicando la técnica LoRA (Low-Rank Adaptation).

```python
from unsloth import FastLanguageModel
import torch

# 1. Cargar modelo y tokenizer
# model_name: ruta del modelo base para entrenar
# load_in_4bit: si se carga con cuantización de 4 bits para ahorrar memoria
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/gemma-4-26b-bnb-4bit",
    max_seq_length = 2048,
    load_in_4bit = True,
)

# 2. Configuración de PEFT (Parameter-Efficient Fine-Tuning)
# r: valor de Rank para LoRA
# target_modules: especificación de los módulos de capa donde se aplicará el entrenamiento
model = FastLanguageModel.get_peft_model(
    model,
    r = 16,
    target_modules = ["q_proj", "k_proj", "v_proj", "o_proj",
                      "gate_proj", "up_proj", "down_proj",],
    lora_alpha = 16,
    lora_dropout = 0,
    bias = "none",
    use_gradient_checkpointing = "unsloth", # Aplicación de checkpointing exclusivo de Unsloth
    random_state = 3407,
)

# [Ejemplo de entrada] Preparación del Dataset de entrenamiento y ejecución del entrenamiento
# [Ejemplo de salida] Creación del modelo con Weights actualizados tras completar el entrenamiento
```

El modelo una vez completado el entrenamiento puede pasar por un proceso de Conversion al formato GGUF para ser desplegado en `llama-server`.

## Rendimiento y resultados

Los resultados de las pruebas del servidor local construido basado en el modelo `Gemma-4-26B` son los siguientes:

1. **Eficiencia de memoria**: Al realizar el entrenamiento con cuantización de 4 bits mediante `Unsloth`, fue posible un entrenamiento estable sin los errores OOM (Out Of Memory) que ocurrían con los métodos tradicionales.
2. **Velocidad de inferencia**: Debido a la escala de 26B parámetros del modelo, se requiere una GPU de alto rendimiento; aunque la velocidad de generación de texto (Tokens per second) es menor que la de una API comercial, se logró un nivel que permite el Streaming de texto en tiempo real.
3. **Casos de uso**:
    - **Scripts de automatización**: Realización de grandes volúmenes de traducción de inglés sin restricciones de costo.
    - **Herramientas de revisión de código**: Procesamiento de código fuente dentro del entorno local para prevenir la fuga de datos y fortalecer la seguridad.

## Conclusión

La construcción de un LLM local combinando `llama.cpp` y `Unsloth` es una estrategia que puede resolver simultáneamente dos desafíos clave: la eficiencia de costos y la seguridad de los datos. El proceso de superar las limitaciones de hardware mediante la tecnología de Quantization y obtener modelos personalizados optimizados para propósitos específicos a través de un Fine-tuning eficiente será un elemento esencial para la construcción de agentes de IA, tanto para individuos como para empresas.