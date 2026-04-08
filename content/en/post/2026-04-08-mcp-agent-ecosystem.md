---
title: "Building an AI Agent Ecosystem with MCP"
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

## Overview

The performance of an AI Agent does not rely solely on the reasoning capabilities of the Large Language Model (LLM). For an agent to interact with the external environment and perform practical tasks, integration with various tools—such as file system access, code execution, and web browsing—is essential. Previously, the conventional approach required designing individual API interfaces for each service and connecting them to the agent, which was cumbersome. However, with the introduction of MCP (Model Context Protocol) by Anthropic, these issues can now be resolved in a standardized manner.

MCP is a standard protocol that unifies communication specifications between AI models, external data sources, and tools. It functions similarly to a USB (Universal Serial Bus) port for hardware, providing an environment where agent capabilities can be expanded immediately simply by connecting a compliant server.

## Architecture and Scalability

In this project, we built an agent ecosystem by integrating various MCP servers, including Git, Docker, File System, Browser, and Shell, based on MCP. As a result, we successfully operated a total of 17 MCP servers, expanding the number of tools available to the agent to over 117.

To address the "Context Window Saturation" and "Tool Selection Error" problems that arise as the number of tools grows rapidly, we designed the following hierarchical structure:

1.  **Protocol Layer**: Standardized connection of tools and data sources via MCP.
2.  **Retrieval Layer (ScaleMCP)**: Dynamic tool selection based on hybrid search.
3.  **Abstraction Layer (LiteLLM)**: Provides a model provider-independent interface.
4.  **Memory Layer (mem0 & ChromaDB)**: Long-term memory storage to maintain user context.
5.  **Service Layer (FastAPI)**: Provides an OpenAI-compatible API server.

## Core Implementation

### 1. ScaleMCP: Hybrid Search-Based Tool Selection

When the number of tools becomes massive, it becomes impossible to include the specifications of every tool in the prompt. To solve this, we implemented ScaleMCP, which introduces the concept of RAG (Retrieval-Augmented Generation) into the tool selection process.

Simple semantic search relies only on semantic similarity, which can lead to missing tools that contain specific keywords. To complement this, we applied a hybrid search method that combines 70% semantic search with 30% keyword search. This allowed us to maintain stable search accuracy even as the number of tools increased.

### 2. Model Abstraction using LiteLLM

To escape dependency on specific models, we abstracted the backend using LiteLLM. This provides the flexibility to switch between various model engines, such as OpenAI, Ollama, and llama.cpp, without modifying the code.

```python
from litellm import completion

# You can instantly switch from OpenAI to a local Ollama environment 
# just by changing the model name
# input: {"content": "Hello?", "role": "user"}
# output: LLM response object (OpenAI compliant)
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "Hello?", "role": "user"}]
)
```

### 3. Long-term Memory System

To ensure agent continuity, we built a memory system combining mem0 and ChromaDB. The system extracts user conversation context and characteristic information, stores it in the vector database ChromaDB, and reconstructs the relevant context to inject into the prompt during queries. This enables personalized responses that reflect past task history and user preferences.

## Performance and Results

The built system was deployed as an OpenAI-compatible API server based on FastAPI. By adhering to the OpenAI API specification, we secured compatibility that allows for immediate integration with various existing LLM libraries and frameworks without modification.

| Category | Applied Technology | Key Role |
| :--- | :--- | :--- |
| **Protocol** | MCP | Standardizing tool and data connections |
| **Search** | Hybrid (Semantic 70% + Keyword 30%) | Optimizing tool selection accuracy |
| **Model Interface** | LiteLLM | Ensuring model switching flexibility |
| **Memory** | mem0 + ChromaDB | Storing user context and long-term memory |
| **Serving** | FastAPI | Providing OpenAI-compatible API |

## Conclusion

The key to building an AI agent ecosystem lies beyond the performance of the model; it depends on how you design the flexible transition (Model Agnostic) between tools, memory, and models. The emergence of a standard protocol like MCP is transforming the way agents interact with the outside world into something more systematic and scalable.