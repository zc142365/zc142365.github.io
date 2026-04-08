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

Últimamente, al trabajar en la creación de agentes de IA, el mayor dolor de cabeza ha sido cómo conectar las "herramientas" (Tools). Para que un agente sea inteligente, no basta con que hable bien; debe ser capaz de leer archivos, ejecutar código e incluso navegar por la web. Sin embargo, el proceso de implementar cada una de estas funciones mediante una API y entregárselas al agente era realmente tedioso. Entonces, Anthropic lanzó MCP (Model Context Protocol), y me di cuenta de que es un protocolo estándar que podría cambiar las reglas del juego por completo.

En pocas palabras, MCP es un intento de unificar los estándares de comunicación entre los modelos de IA, las fuentes de datos externas y las herramientas. Antes, había que diseñar una interfaz nueva para cada servicio, pero con MCP, la sensación es similar a conectar un puerto USB: simplemente lo enchufas siguiendo el estándar y ya está conectado.

De hecho, construí un ecosistema de agentes basado en este protocolo y su escala creció mucho más de lo que esperaba. A medida que conectaba diversos servidores MCP como Git, Docker, sistemas de archivos, navegadores y Shell, terminé operando más de 17 servidores MCP, lo que resultó en un nivel donde un solo agente podía utilizar más de 117 herramientas.

Sin embargo, al tener tantas herramientas, surgió un nuevo problema. No puedes lanzar la información de cientos de herramientas al prompt de una sola vez, ya que el context window se llenaría rápidamente y el modelo empezaría a dudar sobre qué herramienta utilizar. Para resolver esto, desarrollé un método llamado ScaleMCP.

ScaleMCP introduce el concepto de RAG (Retrieval-Augmented Generation) en el proceso de selección de herramientas. Cuando llega la pregunta de un usuario, el sistema analiza la intención de la consulta para identificar primero qué herramienta es la más necesaria para la situación actual entre la multitud de opciones disponibles. Al principio, solo utilizaba Semantic Search (búsqueda semántica) basada en similitud semántica, pero a veces cometía el error de traer herramientas irrelevantes. Por ello, apliqué un enfoque híbrido mezclando un 30% de Keyword Search (búsqueda por palabras clave). Al combinar un 70% de búsqueda semántica con un 30% de palabras clave, pude confirmar que la precisión aumentaba notablemente, sin importar cuántas herramientas hubiera.

La elección del LLM, que actúa como el cerebro del agente, también es crucial. Si te vuelves dependiente de un modelo específico, será muy difícil cambiarte cuando aparezca uno con mejor rendimiento. Por eso, utilicé LiteLLM para abstraer el backend. Gracias a esto, sin cambiar una sola línea de código, puedo pasar de usar OpenAI a cambiar rápidamente a modelos en un entorno local con Ollama o llama.cpp, lo que mejora enormemente la eficiencia del desarrollo.

Como se puede ver en la documentación oficial de LiteLLM, es muy conveniente porque, con solo cambiar el nombre del modelo, el método de llamada es prácticamente el mismo.

```python
from litellm import completion

# Puedes pasar de OpenAI a Ollama simplemente cambiando el nombre del modelo
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "Hola?", "role": "user"}]
)
```

Para que un agente sea inteligente, la "memoria" es esencial. No basta con recordar el flujo de la conversación; debe ser capaz de almacenar a largo plazo las preferencias del usuario o el contexto de tareas realizadas anteriormente. Para resolver esto, construí un sistema de memoria a largo plazo combinando mem0 y ChromaDB. El método consiste en extraer información característica del usuario, guardarla en la base de datos vectorial ChromaDB y recuperarla cuando sea necesario. Me sorprendió ver cómo el agente podía entender de inmediato cuando le decía: "Sobre aquel proyecto que mencionamos la última vez".

Finalmente, para convertir este sistema de agentes en un servicio real, utilicé FastAPI. En lugar de usarlo solo internamente, lo construí como un servidor API compatible con OpenAI para que otras aplicaciones o frontends pudieran llamarlo fácilmente. Al seguir exactamente el estándar de la API de OpenAI, la gran ventaja fue que podía utilizar diversas librerías de LLM ya existentes sin necesidad de modificarlas.

En conclusión, construir un ecosistema de agentes de IA es una batalla que va más allá de simplemente usar bien un modelo; se trata de cómo diseñar la integración fluida entre herramientas, memoria y la transición entre modelos. Con la llegada del estándar MCP, he sentido de primera mano que este proceso se está volviendo mucho más sistemático que antes.