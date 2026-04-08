---
title: "Resumen de mis modelos y datasets en HuggingFace"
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

# Desde la cuantización de LLM hasta la destilación de datos: Por qué subo modelos y datasets a HuggingFace

Últimamente estoy totalmente inmerso en el trabajo de ejecutar LLM (Large Language Models) en entornos locales o ajustarlos para propósitos específicos. Más allá de simplemente usar modelos creados por otros, el proceso de limpiar datos y realizar cuantizaciones para compartirlos me ha enseñado mucho más de lo que esperaba.

Mientras organizo los modelos y datasets que se van acumulando en mi cuenta de HuggingFace ([Jongsim](https://huggingface.co/Jongsim)), quiero dejar constancia de las reflexiones y decisiones que he tomado durante este proceso.

---

## 1. ¿Qué modelos he creado?

Si observas los modelos que he subido, se dividen principalmente en dos ramas: una basada en Llama 3 y otra en la serie Qwen, que es la más popular actualmente.

### Serie Llama 3
Dentro de la base de Llama 3, tengo el modelo `Llama-3-MAAL-8B-Instruct`. Es una versión ajustada para un propósito específico y la he distribuido en dos formatos: EXL2 y GPTQ. También he subido el modelo Llama 3 70B cuantizado en EXL2, pensado para que los usuarios con GPUs de gama alta puedan probarlo.

### Serie Qwen 3.5 & Heretic (Enfoque principal)
De hecho, lo que más tracción está teniendo en mi cuenta es la serie `heretic` basada en Qwen 3.5. El modelo `Qwen3.5-35B-A3B-heretic` utiliza como base el modelo Qwen 3.5 MoE (Mixture of Experts).

La razón por la que llevan nombres como 'heretic' o 'abliterated' es porque he mitigado la 'censura' del modelo. Hoy en día, muchos modelos buscan ser "demasiado seguros", lo que resulta en respuestas excesivamente de manual o en evasivas como "como IA, es difícil responder a esto". Para solucionar esto, esta serie utiliza técnicas para eliminar (abliteration) ciertos componentes que inducen respuestas de rechazo o ha sido ajustada para ofrecer respuestas más libres.

Especialmente, la versión `Opus-4.6-Distilled` es el resultado de un esfuerzo por transferir la capacidad de razonamiento de modelos de nivel Claude 3.5/4.6 Opus.

---

## 2. El mundo de la cuantización (Quantization): EXL2, GGUF, GPTQ

Al crear un modelo, la mayor preocupación es: "¿en qué formato lo distribuyo?". La clave es el equilibrio entre rendimiento y memoria.

### GPTQ (Post-Training Quantization)
Es el método utilizado en modelos como `Llama-3-MAAL-8B-Instruct-v0.1-GPTQ`. Es el más popular para comprimir modelos a unos 4 bits. Es fácil de implementar y tiene una excelente compatibilidad con la librería `transformers`. Sin embargo, su desventaja es que es difícil ajustar el número de bits con mucha precisión.

### GGUF (llama.cpp)
Aquí entran los modelos `Qwen3.5-35B-A3B-heretic-GGUF`. Es el formato utilizado en el proyecto `llama.cpp` y es imbatible cuando se ejecutan LLM en entornos de CPU o Apple Silicon (M1/M2/M3). Su eficiencia de memoria es increíble y tiene una capacidad excelente para utilizar la RAM del sistema cuando la VRAM es insuficiente.

### EXL2 (ExLlamaV2)
Es mi formato favorito. Modelos como `Qwen2.5-32B-AGI-4.5bpw-exl2` utilizan este formato. La mayor ventaja de EXL2 es que permite un **'ajuste fino por bits'**.

Mientras que GPTQ suele saltar en bloques de 4 bits, en EXL2 puedes definir el número de bits con decimales, como 4.2bpw, 4.5bpw o 4.7bpw. Si mi GPU tiene 24GB de VRAM pero el modelo pesa 25GB, puedo reducirlo ligeramente a 4.7bpw para lograr una configuración "all-in-one" perfecta.

### bpw (bits per weight) y el compromiso de rendimiento (trade-off)
A través de mi experiencia, he notado que cuanto menor es el bpw, el uso de memoria disminuye drásticamente, pero la inteligencia (Perplexity) también cae.

- **Menos de 4.0bpw**: El modelo es ligero, pero se nota que se vuelve "torpe" en razonamientos lógicos complejos.
- **4.5bpw ~ 5.0bpw**: Es el "sweet spot" que más recomiendo. La diferencia de rendimiento percibido respecto al modelo original es casi nula, pero ahorras casi la mitad de memoria.
- **Más de 6.0bpw**: Se acerca casi al original (FP16), pero a veces me pregunto si realmente vale la pena llegar a ese nivel.

---

## 3. Datasets: Destilando (Distillation) la inteligencia de Claude

He dedicado tanto esfuerzo a los datasets como a los modelos. No se trata solo de extraer datos de internet, sino de centrarse en enseñar el 'proceso de pensamiento' de modelos de alto rendimiento.

### Dataset de razonamiento Claude Opus
La serie `claude-opus-4.6-reasoning-12k` es mi trabajo más meticuloso. He extraído y organizado el 'proceso de pensamiento paso a paso (Chain of Thought)' que muestran los modelos de élite como Claude 3.5/4.6 Opus al resolver problemas.

No contiene solo la respuesta correcta, sino el flujo lógico de "por qué se llegó a esa conclusión". He dividido esto en versiones en inglés (`en`) y coreano (`ko`), y he pasado por un proceso de filtrado (`filtered`) para elevar la calidad.

Si entrenas un modelo con este dataset, el modelo no solo aprenderá a predecir la siguiente palabra, sino a 'aprender a pensar mientras habla'. Creo que este es el secreto de por qué el modelo `heretic-Opus-4.6-Distilled` tiene tantas descargas.

### Datasets de SFT (Supervised Fine-Tuning)
Los datasets `sft-stage1-reasoning` y `sft-stage2-tools` sirven para asentar las bases del modelo.
- **Stage 1**: Refuerza la capacidad de razonamiento lógico.
- **Stage 2**: Enseña al modelo cómo utilizar herramientas externas (Tool/Function Calling).

Es necesario construir estos datasets por etapas para que el modelo pueda actuar como un 'agente' y no solo como un chatbot simple.

---

## 4. Reacción de la comunidad y el significado de compartir

Como resultado, el modelo `Qwen3.5-35B-A3B-heretic-GGUF` ha superado las 800 descargas, y varios otros modelos superan las cientos de descargas. Me siento muy satisfecho cuando recibo feedback sobre los modelos `abliterated`, diciendo cosas como "las respuestas son mucho más directas" o "estaba frustrado por la censura, pero esto es diferente".

Mis razones para crear estos modelos y datasets son claras:
1. **Superar los límites del LLM local**: Quería obtener un rendimiento de nivel superior en mi propia computadora sin depender de costosas APIs en la nube.
2. **Demostrar el valor de los datos**: Quería mostrar directamente que un buen modelo proviene, en última instancia, de buenos datos.
3. **Contribuir al Open Source**: Esperaba que los formatos optimizados que tanto esfuerzo me costó crear (como EXL2) fueran de ayuda real para otros desarrolladores.

---

## 5. Consejos prácticos (Quick Start)

Para quienes quieran probar mis modelos, dejo una pequeña guía.

### Cómo usar modelos EXL2 (ExLlamaV2)
Para obtener el máximo rendimiento de un modelo EXL2, debes usar la librería `exllamav2`.

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# Configuración del modelo
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# Para el bucle de inferencia, lo más preciso es consultar la documentación oficial
# https://github.com/turboderp/exllamav2
```

### Cómo usar modelos GGUF (llama.cpp)
GGUF es muy sencillo porque puedes ejecutarlo directamente desde la terminal.

```bash
# Ejemplo de ejecución tras compilar llama.cpp
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Why is the sky blue?" \
       -n 512 --color
```

### Cómo cargar un dataset con Transformers
Si quieres usar mis datasets para entrenamiento, hazlo de esta manera:

```python
from datasets import load_dataset

# Cargar dataset de razonamiento en coreano
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")
print(dataset['train'][0]['instruction'])
```

---

## Conclusión

El campo de los LLM cambia increíblemente rápido. El modelo más avanzado de ayer puede ser el modelo antiguo de hoy. Sin embargo, la 'intuición' que se gana al cuantizar modelos y refinar datos parece ser algo permanente.

Seguiré llenando mi página de HuggingFace con datasets más precisos y modelos de cuantización más eficientes. Si tienes alguna idea o encuentras algún inconveniente al usarlos, no dudes en darme tu feedback. ¡Disfruta de tu experiencia con los LLM locales!