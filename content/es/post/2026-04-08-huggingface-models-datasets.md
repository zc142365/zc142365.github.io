---
title: "Resumen completo de mis modelos y datasets en HuggingFace"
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

# Desde la cuantización de LLM hasta la destilación de datos: Archivo de modelos y datasets en HuggingFace

En este blog técnico, se detallan de manera técnica los objetivos de construcción, las estrategias de Quantization y los procesos de destilación de datos (Distillation) de los diversos Large Language Models (LLM) y datasets alojados en la cuenta de HuggingFace (https://huggingface.co/Jongsim).

## 1. Línea de modelos y características de arquitectura

Los modelos subidos se dividen principalmente en modelos basados en Llama 3 y la serie Qwen. Cada modelo posee Weights optimizados para propósitos específicos.

### Serie Llama 3
El modelo `Llama-3-MAAL-8B-Instruct` es un modelo sometido a Fine-tuning para tareas específicas. Se distribuye en formatos GPTQ (Post-Training Quantization) y EXL2 (ExLlamaV2) para que el usuario pueda elegir según su entorno. Además, se incluye una versión EXL2 del modelo Llama 3 70B para pruebas en entornos de GPU de alto rendimiento (VRAM de 80GB o más).

### Serie Qwen 3.5 & Heretic
La serie `heretic`, que presenta la mayor utilidad, se basa en la arquitectura Qwen 3.5 MoE (Mixture of Experts).

* **Técnica de Abliteration (Eliminación de componentes de rechazo)**: Se ha aplicado una técnica para eliminar componentes específicos en el Weight Space que inducen respuestas de rechazo, con el fin de mitigar la censura excesiva del modelo. Esto permite que el modelo reduzca respuestas evasivas como "Es difícil responder como una IA" y genere respuestas más libres e intuitivas.
* **Opus-4.6-Distilled**: Un modelo que aplica técnicas de Knowledge Distillation para transferir la capacidad de razonamiento de los modelos Claude 3.5/4.6 Opus.

## 2. Comparación técnica por formato de Quantization

Para encontrar el punto óptimo entre el Memory Footprint y el Inference Performance durante la distribución de modelos, utilizamos tres formatos principales.

### GPTQ (Post-Training Quantization)
Tiene la mayor compatibilidad con la librería `transformers` y está optimizado para la compresión en unidades de 4 bits. Su implementación es estandarizada, lo que permite un uso generalizado, pero tiene la característica de que es difícil ajustar con precisión el número de bits (Bit).

### GGUF (llama.cpp)
Es el formato utilizado por el framework `llama.cpp` y muestra una alta eficiencia en inferencia por CPU y entornos Apple Silicon (M1/M2/M3). Gracias a la tecnología de Memory Mapping (mmap), tiene una capacidad excelente para utilizar la RAM del sistema cuando la VRAM es insuficiente.

### EXL2 (ExLlamaV2)
Es el formato que permite el control más preciso en entornos GPU. El núcleo de EXL2 es el **control detallado por bits (Fractional Bit-rate Control)**.

* **Precisión de bits**: A diferencia de GPTQ, que utiliza bits enteros, EXL2 admite configuraciones de bits (bits per weight, bpw) con decimales, como 4.2bpw, 4.5bpw o 4.7bpw.
* **Optimización de VRAM**: Por ejemplo, en un entorno con 24GB de VRAM disponibles, si el tamaño del modelo es de 25GB, se puede ajustar finamente el bpw de 4.7 a 4.5 para lograr una carga completa del modelo dentro de la VRAM (All-in-one loading).

### Análisis de Trade-off de rendimiento según el bpw

| Rango de bpw | Eficiencia de memoria | Rendimiento de inferencia (Perplexity) | Uso recomendado |
| :--- | :--- | :--- | :--- |
| **Menor a 4.0** | Muy alta | Degradación drástica del rendimiento | Pruebas en dispositivos de gama baja |
| **4.5 ~ 5.0** | Alta | Diferencia mínima respecto al original (FP16) | **Sweet Spot óptimo** |
| **6.0 o más** | Baja | Casi idéntico al original | Investigación de alta precisión y benchmarks |

## 3. Construcción de Datasets: Destilación (Distillation) de la capacidad de razonamiento

La inteligencia de un modelo está directamente ligada a la calidad de sus datos de entrenamiento. En lugar de una simple recolección de texto, nos hemos centrado en enseñar el proceso de pensamiento de modelos de alto rendimiento.

### Dataset de Claude Opus Reasoning
La serie `claude-opus-4.6-reasoning-12k` se construyó extrayendo el **proceso de pensamiento paso a paso (Chain of Thought, CoT)** de los modelos de nivel superior.

1. **Extracción de datos**: Se captura el flujo lógico que genera Claude 3.5/4.6 Opus al resolver problemas complejos.
2. **Separación por idioma**: Se configuran de forma independiente los datasets en inglés (`en`) y coreano (`ko`).
3. **Filtrado (Filtering)**: Se realiza un proceso de refinamiento para eliminar datos de baja calidad o con saltos lógicos.

Los modelos entrenados con este dataset adquieren la capacidad de generar respuestas basadas en relaciones causales lógicas, yendo más allá de la simple predicción de palabras.

### Configuración por etapas de SFT (Supervised Fine-Tuning)
Para fortalecer las funciones de Agente del modelo, construimos datasets de SFT por etapas.

* **Stage 1 (Reasoning)**: Refuerzo de la capacidad de razonamiento lógico y resolución de problemas.
* **Stage 2 (Tools)**: Aprendizaje de Function Calling y el uso de herramientas externas.

## 4. Guía de uso práctico (Quick Start)

### Inferencia de modelos EXL2 (ExLlamaV2)
Los modelos EXL2 se cargan utilizando la librería `exllamav2`.

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# Cargar ruta del modelo y configuración
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# Ejecutar proceso de inferencia
# Para implementación detallada, consulte la documentación oficial (https://github.com/turboderp/exllamav2)
```

### Ejecución de modelos GGUF (llama.cpp)
Se puede ejecutar inmediatamente a través de `llama.cpp` en un entorno de terminal.

```bash
# Ejemplo de ejecución de modelo GGUF
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Explain the concept of quantum entanglement." \
       -n 512 --color
```

**Ejemplo de entrada/salida:**
* **Input**: `Explain the concept of quantum entanglement.`
* **Output**: (Salida de la explicación lógica del modelo)

### Carga de Datasets (HuggingFace Datasets)
Los datasets construidos pueden utilizarse inmediatamente para el entrenamiento a través de la librería `datasets`.

```python
from datasets import load_dataset

# Cargar dataset de razonamiento en coreano
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")

# Verificar muestra de datos
print(f"Instruction: {dataset['train'][0]['instruction']}")
print(f"Response: {dataset['train'][0]['response']}")
```

**Ejemplo de salida:**
```text
Instruction: [Problema matemático o acertijo lógico]
Response: [Respuesta correcta que incluye el proceso de pensamiento paso a paso (CoT)]
```

## 5. Conclusión

Para responder a la velocidad de evolución de la tecnología LLM, la optimización de la cuantización y la construcción de datasets de alta calidad son esenciales. Los modelos y datasets de este repositorio tienen como objetivo maximizar la utilidad de los LLM en entornos locales y desplegar eficientemente la capacidad de razonamiento de los modelos de alto rendimiento. Compartiremos arquitecturas de modelos optimizadas mediante actualizaciones continuas.