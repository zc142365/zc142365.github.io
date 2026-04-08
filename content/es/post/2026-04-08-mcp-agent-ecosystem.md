---
title: "Construyendo un ecosistema de agentes de IA con MCP"
date: 2026-04-08T14:36:59+09:00
draft: false
tags:
  - MCP
  - AI
  - Agent
  - Python
  - FastAPI
categories:
  - AI/ML
---

## Resumen

El rendimiento de un AI Agent no depende únicamente de la capacidad de razonamiento del LLM. Para que un agente pueda interactuar con el entorno externo y realizar tareas reales, es esencial la integración con diversas herramientas (Tools), como el acceso al sistema de archivos, la ejecución de código y la navegación web. Los métodos tradicionales requerían el diseño de interfaces API individuales para cada servicio y su conexión manual al agente, lo cual resultaba tedioso. Sin embargo, con la llegada de MCP (Model Context Protocol) 발표 por Anthropic, este problema puede resolverse de una manera estandarizada.

MCP es un protocolo estándar que unifica las especificaciones de comunicación entre los modelos de IA, las fuentes de datos externas y las herramientas. Funciona de manera similar al puerto USB (Universal Serial Bus) del hardware: al conectar un servidor que cumpla con el estándar, se puede expandir instantáneamente la funcionalidad del agente.

## Arquitectura y Escalabilidad

En este proyecto, hemos construido un ecosistema de agentes integrando diversos servidores MCP, tales como Git, Docker, File System, Browser y Shell, basándonos en MCP. Como resultado, hemos logrado operar un total de 17 servidores MCP, expandiendo el número de herramientas disponibles para el agente a más de 117.

Para resolver los problemas de "saturación del Context Window" y "errores de selección de herramientas (Tool Selection Error)" que surgen al aumentar drásticamente el número de herramientas, diseñamos la siguiente estructura jerárquica:

1.  **Protocol Layer**: Conexión estandarizada de herramientas y fuentes de datos a través de MCP.
2.  **Retrieval Layer (ScaleMCP)**: Selección dinámica de herramientas basada en búsqueda híbrida.
3.  **Abstraction Layer (LiteLLM)**: Provisión de una interfaz independiente del proveedor (Provider) del modelo.
4.  **Memory Layer (mem0 & ChromaDB)**: Almacenamiento de memoria a largo plazo para mantener el contexto del usuario.
5.  **Service Layer (FastAPI)**: Provisión de un servidor API compatible con OpenAI.

## Implementación Clave

### 1. ScaleMCP: Selección de herramientas basada en búsqueda híbrida

Cuando el número de herramientas es masivo, resulta imposible incluir todas las especificaciones (Specification) en el prompt. Para solucionar esto, implementamos ScaleMCP, que introduce el concepto de RAG (Retrieval-Augmented Generation) en el proceso de selección de herramientas.

La búsqueda semántica (Semantic Search) simple depende únicamente de la similitud semántica, lo que puede causar que se omitan herramientas que contienen palabras clave específicas. Para compensar esto, aplicamos un método de búsqueda híbrida (Hybrid Search) que combina un 70% de búsqueda semántica con un 30% de búsqueda por palabras clave (Keyword Search). Esto nos permitió mantener una precisión de búsqueda estable incluso con el incremento del número de herramientas.

### 2. Abstracción de modelos mediante LiteLLM

Para evitar la dependencia (Dependency) de un modelo específico, abstrajimos el backend utilizando LiteLLM. Esto nos otorgó la flexibilidad de cambiar entre diversos motores de modelos como OpenAI, Ollama o llama.cpp sin necesidad de modificar el código.

```python
from litellm import completion

# Es posible cambiar instantáneamente de OpenAI a un entorno local de Ollama solo cambiando el nombre del modelo
# input: {"content": "¡Hola!", "role": "user"}
# output: Objeto de respuesta del LLM (cumple con el estándar de OpenAI)
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "¡Hola!", "role": "user"}]
)
```

### 3. Sistema de memoria a largo plazo (Long-term Memory)

Para garantizar la continuidad del agente, construimos un sistema de memoria combinando mem0 y ChromaDB. El sistema extrae el contexto de la conversación y la información característica del usuario para almacenarla en ChromaDB, una base de datos vectorial (Vector Database). Al realizar una consulta, se reconstruye el contexto relevante y se inyecta en el prompt. Esto permite respuestas personalizadas que reflejan el historial de tareas pasadas o las preferencias del usuario.

## Rendimiento y Resultados

El sistema construido se desplegó en forma de un servidor API compatible con OpenAI basado en FastAPI. Al cumplir con el estándar de la API de OpenAI, aseguramos la compatibilidad para integrar instantáneamente diversas librerías y frameworks de LLM existentes sin necesidad de modificaciones.

| Categoría | Tecnología Aplicada | Rol Principal |
| :--- | :--- | :--- |
| **Protocol** | MCP | Estandarización de conexión de herramientas y datos |
| **Search** | Hybrid (Semantic 70% + Keyword 30%) | Optimización de la precisión en la selección de herramientas |
| **Model Interface** | LiteLLM | Flexibilidad para el cambio de modelos |
| **Memory** | mem0 + ChromaDB | Almacenamiento de contexto de usuario y memoria a largo plazo |
| **Serving** | FastAPI | Provisión de API compatible con OpenAI |

## Conclusión

La clave para construir un ecosistema de agentes de IA reside en cómo se diseñan las herramientas (Tool), la memoria (Memory) y la transición flexible entre modelos (Model Agnostic), más allá del rendimiento del modelo en sí. La aparición de un protocolo estándar como MCP está transformando la manera en que los agentes interactúan con el mundo exterior, haciéndola más sistemática y escalable.