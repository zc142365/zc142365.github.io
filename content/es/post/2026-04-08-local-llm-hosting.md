---
title: "Hosting LLM local: Construyendo tu propio servidor de IA con llama.cpp"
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

Últimamente, al usar LLM (Large Language Model), uno se da cuenta de que los costes de API pueden ser más alarmantes de lo esperado. Especialmente cuando realizas llamadas masivas a modelos de alto rendimiento como GPT-4, a menudo te llevas una sorpresa al ver la factura mensual. Además, al trabajar en tareas de la empresa o en proyectos personales, a veces da reparo enviar datos sensibles a servidores externos por cuestiones de seguridad. También hay casos en los que necesitas trabajar en entornos sin conexión a internet. Por eso, decidí utilizar mis propios recursos informáticos para ejecutar los modelos de forma local.

La primera herramienta que elegí fue `llama.cpp`. Es un proyecto que se ha convertido casi en el estándar entre quienes intentan ejecutar LLM localmente; al estar escrito en C/C++, es increíblemente ligero y rápido. En particular, la función `llama-server` resultó ser muy útil. Al ejecutarla, se levanta un servidor local que, sorprendentemente, ofrece endpoints compatibles con el estándar de OpenAI API. Esto significa que, si ya tienes código que utiliza el SDK de OpenAI, solo tienes que cambiar el `base_url` por la dirección local para que funcione sin cambios.

Antes de levantar el servidor, es necesario preparar el archivo del modelo, y fue entonces cuando me encontré con el formato `GGUF`. Es el formato de archivo utilizado en el ecosistema de `llama.cpp`, y su clave reside en la cuantización (Quantization). Esta técnica consiste en comprimir los pesos del modelo utilizando menos bits para reducir su tamaño. Por ejemplo, un modelo cuantizado en Q4 (4 bits) tiene un tamaño muy reducido y consume poca memoria, pero podrías notar que la inteligencia del modelo es ligeramente inferior a la original. Por el contrario, Q8 (8 bits) es tan preciso que casi no hay diferencia con el original, pero consume mucha más VRAM. Tras probarlo personalmente, creo que la clave está en encontrar el equilibrio adecuado entre rendimiento y memoria. Cuando quería algo equilibrado, lo más razonable era usar modelos de cuantización intermedia como Q4_K_M.

El modelo que probé en esta ocasión fue Gemma-4-26B. Como el tamaño del modelo era considerable, lo ejecuté con mucha ilusión, pero como era de esperar, los requisitos de VRAM no eran despreciables. Incluso siendo un modelo cuantizado, un modelo de 26B es difícil de ejecutar si no tienes una GPU de gama alta. En la práctica, la velocidad de generación de texto no era extremadamente rápida, pero al ver cómo el texto aparecía carácter por carácter, tuve la certeza de que "esto es utilizable para el día a día".

Sin embargo, cuando el modelo no respondía exactamente según mi intención, hacía falta un fine-tuning. En ese momento, `Unsloth` apareció como el salvador. Su atractivo es que es entre 2 y 5 veces más rápido en entrenamiento que el método convencional de Hugging Face y reduce el uso de VRAM en un 70%. Al probar el entrenamiento con Unsloth, pude confirmar que el proceso se realizaba sin problemas incluso en configuraciones que antes fallaban por falta de memoria (OOM).

Siguiendo el código de referencia proporcionado en la documentación oficial de Unsloth, el proceso para cargar el modelo y prepararlo para el entrenamiento fue el siguiente:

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

Una vez entrenado, si conviertes el modelo de nuevo al formato GGUF y lo subes a `llama-server`, tu propio servidor de LLM personalizado estará listo.

Estoy integrando este servidor local directamente en mi flujo de trabajo real. Por ejemplo, he creado un script que, tras escribir un artículo para el blog, realiza automáticamente la traducción al inglés; es muy cómodo porque puedo ejecutarlo tanto como quiera sin preocuparme por los costes de la API. También he desarrollado una herramienta de automatización que envía el código que escribo al servidor local para que realice una revisión de código (code review). Como todo se procesa dentro de mi entorno local sin temor a que el código se filtre al exterior, la tranquilidad mental es enorme.

Al principio, construir un LLM local parecía una tarea abrumadora, pero combinando herramientas potentes como `llama.cpp` y `Unsloth`, pude crear mi propio entorno de IA mucho más fácilmente de lo que pensaba. En el futuro, a medida que los modelos sean más ligeros y las técnicas de optimización avancen, creo que podremos construir agentes de IA personales mucho más potentes sin necesidad de depender de la nube.