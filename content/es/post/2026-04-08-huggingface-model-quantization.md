---
title: "Cómo cuantizar modelos LLM y compartir datasets en HuggingFace"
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

Últimamente estoy totalmente enganchado a la idea de ejecutar modelos LLM (Large Language Model) de forma local. A medida que los modelos crecen, la presión sobre la VRAM se vuelve más intensa, y de tanto experimentar para solucionar esto, sin darme cuenta he terminado subiendo 13 modelos y 8 datasets a HuggingFace. Al principio solo lo hacía para mi propio uso, pero ver cómo aumentan las descargas me llena de orgullo y me ha motivado a escribir este post para compartir lo que he aprendido en el proceso.

### ¿Qué formato de cuantización debería usar?

Al subir modelos, mi mayor dilema fue el formato de cuantización. Como cada formato tiene ventajas y desventajas muy marcadas, decidí preparar varias versiones para que los usuarios puedan elegir según su situación.

Primero, **GPTQ** es el método más clásico. Se siente como el estándar de la cuantización de 4bit, por lo que su estabilidad es alta y su accesibilidad es excelente, ya que se puede cargar directamente con la librería `transformers`. **AWQ**, por otro lado, cuantiza considerando la importancia de los pesos, por lo que tiende a ofrecer un mejor rendimiento (Perplexity) que GPTQ. Por eso, lo elegí cuando quería preservar al máximo la inteligencia del modelo.

Sin embargo, creo que para los usuarios locales, lo realmente importante es **EXL2** y **GGUF**.

**EXL2** es el formato para los usuarios de `exllamav2`, y es una auténtica maravilla. Su mayor ventaja es que permite ajustar el bpw (bits per weight) de forma muy precisa. Si según mi capacidad de VRAM pienso: "Ah, creo que hasta 4.5bpw cabe", puedo usar exactamente esa cantidad. Al cuantizar la serie Qwen esta vez, subí versiones con fragmentos muy pequeños como 2.55, 4.2, 4.5, 4.7 y 5.0bpw; creo que será muy útil para aquellos usuarios que intentan exprimir el máximo rendimiento justo en el límite de su VRAM.

**GGUF** es el formato imprescindible para los usuarios de `llama.cpp`. Su mayor fortaleza es que, incluso si la VRAM de la GPU es insuficiente, se puede ejecutar de forma híbrida utilizando la CPU y la RAM. Para los usuarios de MacBook (Apple Silicon) o entornos con tarjetas gráficas limitadas, considero que GGUF es, de hecho, la única alternativa viable.

### Los modelos cuantizados: Qwen y Llama-3

El plato fuerte de este trabajo fue la **serie Qwen**. He cuantizado y subido desde Qwen2.5-32B y 72B hasta el reciente Qwen3.5-35B. Como Qwen es un modelo intrínsecamente inteligente, la pérdida de capacidad tras la cuantización fue menor de lo esperado. Especialmente la sensación de ejecutar el modelo 72B con un bpw adecuado en EXL2... es algo que hay que experimentar en persona.

Los modelos **Llama-3** tampoco podían faltar. Al haber tantos referentes de la serie Llama, es muy fácil comparar los resultados de la cuantización.

También he subido algo un poco peculiar: la serie `heretic/abliterated`. Estos son modelos a los que se les ha eliminado la tendencia al "rechazo" (refusal). ¿No les pasa que a veces, al preguntar a un LLM, responde evasivamente con frases como "Es difícil responder como IA" o "Por razones éticas..."? Estos modelos utilizan vectores matemáticos para eliminar esas respuestas de rechazo, logrando que el modelo sea más directo y honesto. Desde un punto de vista práctico, la conversación fluye mucho mejor.

### Construcción de Datasets: Distillation y SFT

No solo he subido modelos; también he dedicado mucho esfuerzo a crear datasets para entrenamiento.

En lo que más me he centrado es en el **dataset de Distillation**. Utilizando modelos como Claude 3.5 Opus (o de rendimiento similar a 4.6), he extraído procesos de reasoning (razonamiento) muy sofisticados. He creado un total de 12k muestras mezclando coreano e inglés, incluyendo procesos de pensamiento paso a paso para que el modelo aprenda "cómo pensar". Al entrenar con estos datos, he confirmado que la capacidad lógica del modelo mejora notablemente.

Además, he construido datasets de SFT (Supervised Fine-Tuning) a gran escala:
- `stage1-reasoning`: Con un volumen de 1.3M de muestras, enfocado en establecer la capacidad de razonamiento básico del modelo.
- `stage2-tools`: Con 350k muestras, destinado a entrenar al modelo en el manejo de herramientas externas (Tool calling).

### Experiencia local y conclusiones

En realidad, el inicio de todo este trabajo fue una necesidad personal: "¿Cómo puedo ejecutar estos modelos tan grandes en mi ordenador de forma fluida?". Al cuantizarlos y probarlos localmente, el proceso de monitorear el uso de VRAM mientras ajusto el bpw con EXL2 resulta bastante divertido. Hay una gran satisfacción al cargar un modelo que ocupa justo el límite de mi memoria GPU y ver cómo empieza a generar texto sin problemas.

Desde que los subí a HuggingFace, he estado observando la reacción de la comunidad. Ver cómo suben las descargas me hace sentir que los datasets y modelos en los que tanto he trabajado están siendo útiles para alguien. Especialmente porque hay mucha gente buscando modelos EXL2 con configuraciones de bpw específicas, así que tengo pensado distribuir modelos con ajustes de bits aún más detallados en el futuro.

Si alguien ha probado mis modelos o datasets, me encantaría recibir feedback a través de comentarios o Issues. ¡Espero que todos disfruten de su vida con LLM locales!

---

**Documentación oficial y ejemplos de uso de referencia**

**1. Ejemplo de uso de ExLlamaV2 (Carga de modelo EXL2)**
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)
```

**2. Ejemplo de uso de llama.cpp (Ejecución de modelo GGUF)**
```bash
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"
```

**3. Ejemplo de uso de Transformers (Carga de modelo GPTQ/AWQ)**
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")