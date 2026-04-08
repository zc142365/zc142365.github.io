---
title: "Construire un écosystème d'agents IA avec MCP"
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

Ces derniers temps, en travaillant sur la création d'agents IA, le problème le plus épineux était la manière d'intégrer des "outils" (Tools). Pour qu'un agent soit réellement intelligent, il ne doit pas seulement bien parler, il doit aussi être capable de lire des fichiers, d'exécuter du code ou de naviguer sur le Web. Or, le processus consistant à implémenter chaque fonction via une API pour la transmettre à l'agent était extrêmement fastidieux. C'est alors qu'Anthropic a lancé le MCP (Model Context Protocol), et j'ai rapidement réalisé qu'il s'agissait d'un protocole standard capable de changer la donne.

Pour faire simple, le MCP est une tentative d'unifier les normes de communication entre les modèles d'IA, les sources de données externes et les outils. Auparavant, il fallait concevoir une nouvelle interface pour chaque service ; avec le MCP, on a l'impression de pouvoir simplement "brancher" les composants comme des ports USB, selon une norme établie.

En réalité, j'ai construit un écosystème d'agents basé sur ce protocole, et sa dimension a dépassé mes espérances. En connectant successivement divers serveurs MCP tels que Git, Docker, le système de fichiers, le navigateur ou encore le Shell, je me suis retrouvé à gérer plus de 17 serveurs MCP. En conséquence, un seul agent a fini par disposer de plus de 117 outils utilisables.

Cependant, l'accumulation excessive d'outils a engendré un nouveau problème. On ne peut pas envoyer les informations de centaines d'outils d'un coup dans le prompt, car la fenêtre de contexte (context window) se sature instantanément, et le modèle finit par hésiter sur l'outil à utiliser. Pour résoudre cela, j'ai conçu une approche appelée ScaleMCP.

ScaleMCP introduit le concept de RAG (Retrieval-Augmented Generation) dans le processus de sélection des outils. Lorsqu'une question de l'utilisateur arrive, le système analyse l'intention de la question pour identifier d'abord l'outil le plus pertinent parmi la multitude disponible. Comme la recherche sémantique (Semantic Search) seule entraînait parfois des erreurs en sélectionnant des outils non pertinents, j'ai appliqué une méthode hybride en intégrant environ 30 % de recherche par mots-clés (Keyword Search). En combinant 70 % de sémantique et 30 % de mots-clés, j'ai constaté que la précision augmentait de manière significative, peu importe le nombre d'outils.

Le choix du LLM, qui fait office de "cerveau" de l'agent, est également crucial. Si l'on devient trop dépendant d'un modèle spécifique, il devient difficile de changer lorsque des modèles plus performants sortent. C'est pourquoi j'ai utilisé LiteLLM pour abstraire le backend. Grâce à cela, sans modifier une seule ligne de code, je peux passer d'OpenAI à des modèles locaux comme Ollama ou llama.cpp, ce qui améliore considérablement l'efficacité du développement.

Comme on peut le voir dans la documentation officielle de LiteLLM, il suffit de changer le nom du modèle pour que la méthode d'appel reste pratiquement identique, ce qui est très pratique.

```python
from litellm import completion

# En passant d'OpenAI, il suffit de changer le nom du modèle pour basculer sur Ollama
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "Salut ?", "role": "user"}]
)
```

Pour qu'un agent soit intelligent, la "mémoire" est indispensable. Il ne doit pas seulement se souvenir du flux de la conversation, mais aussi stocker à long terme les préférences de l'utilisateur et le contexte des tâches passées. Pour relever ce défi, j'ai construit un système de mémoire à long terme en combinant mem0 et ChromaDB. Le principe consiste à extraire les informations caractéristiques de l'utilisateur pour les stocker dans la base de données vectorielle ChromaDB, puis à les récupérer au besoin. J'ai été impressionné de voir l'agent comprendre immédiatement quand je disais : "Tu sais, ce projet dont on a parlé la dernière fois...".

Enfin, pour transformer ce système d'agent en un véritable service, j'ai utilisé FastAPI. Plutôt que de le garder pour un usage interne, je l'ai conçu sous la forme d'un serveur API compatible avec OpenAI, afin qu'il puisse être facilement appelé par d'autres applications ou interfaces frontend. Comme il respecte scrupuleusement les spécifications de l'API d'OpenAI, l'un des grands avantages est de pouvoir utiliser les bibliothèques LLM existantes sans aucune modification.

En fin de compte, construire un écosystème d'agents IA est un combat qui dépasse la simple utilisation de modèles ; c'est une question de conception de la flexibilité entre les outils, la mémoire et la transition entre les modèles. Avec l'émergence d'un standard comme le MCP, je ressens physiquement que ce processus devient beaucoup plus structuré qu'auparavant.