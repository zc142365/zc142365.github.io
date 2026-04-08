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

Lately, while working on building AI agents, the biggest headache has been the issue of how to attach "tools." For an agent to be truly smart, it shouldn't just be good at talking; it needs to be able to actually read files, execute code, and browse the web. However, the process of implementing each of these functions as an API and handing them over to the agent was incredibly tedious. Then Anthropic released MCP (Model Context Protocol), and I realized this could be a complete game-changer as a standardized protocol.

Simply put, MCP is an attempt to unify the communication standards between AI models and external data sources or tools. In the past, you had to design a new interface for every single service, but with MCP, it feels like plugging in a USB port—you just connect it according to the standard, and it works immediately.

I actually tried building an agent ecosystem based on this protocol, and the scale grew much larger than I expected. As I connected various MCP servers like Git, Docker, file systems, browsers, and Shell one by one, I eventually ended up operating over 17 MCP servers. As a result, the number of tools available to a single agent reached over 117.

However, having too many tools created a new problem. You can't just throw information about hundreds of tools into a prompt all at once, or the context window will fill up instantly, and the model will start getting confused about which tool to use. To solve this, I developed a method called ScaleMCP.

ScaleMCP introduces the concept of RAG (Retrieval-Augmented Generation) into the tool selection process. When a user's question comes in, the system analyzes the intent and first identifies which tool is most needed for the current situation among the vast array of tools. Since relying solely on Semantic Search (which only considers semantic similarity) occasionally led to picking the wrong tool, I applied a hybrid approach by mixing in about 30% Keyword Search. By combining them at a ratio of 70% semantic and 30% keyword, I saw a noticeable increase in accuracy, no matter how many tools were available.

Choosing the LLM that acts as the agent's "brain" is also crucial. If you become too dependent on a specific model, it becomes very difficult to switch when a better-performing model is released later. To prevent this, I used LiteLLM to abstract the backend. This allowed me to switch from OpenAI to local models like Ollama or llama.cpp seamlessly without changing a single line of code, which massively improved development efficiency.

As you can see in the official LiteLLM documentation, it is incredibly convenient because the calling method remains almost identical; you just change the model name.

```python
from litellm import completion

# You can switch from OpenAI to Ollama just by changing the model name
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "Hello?", "role": "user"}]
)
```

For an agent to be truly intelligent, "memory" is essential. It shouldn't just remember the flow of a conversation; it needs to be able to store user preferences and the context of past tasks over the long term. To solve this, I built a long-term memory system by combining mem0 and ChromaDB. The system extracts characteristic information about the user, stores it in the vector database ChromaDB, and retrieves it whenever needed. I was genuinely impressed when the agent could immediately understand a prompt like, "About that project I mentioned last time..."

Finally, to turn this agent system into an actual service, I used FastAPI. Instead of just using it internally, I built it as an OpenAI-compatible API server so that other apps or frontends could easily call it. Since it follows the OpenAI API specification, a huge advantage was that I could use various existing LLM libraries without any modifications.

Ultimately, building an AI agent ecosystem seems to be a battle of how you design the integration of tools, memory, and the flexible transition between models, going beyond just using a model well. With the emergence of a standard like MCP, I could personally feel that this process is becoming much more systematic than before.