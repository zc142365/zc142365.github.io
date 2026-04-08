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

## Présentation

La performance d'un AI Agent ne dépend pas uniquement des capacités de raisonnement du LLM. Pour qu'un agent puisse interagir avec l'environnement extérieur et accomplir des tâches concrètes, l'intégration de divers outils (Tools) tels que l'accès au système de fichiers, l'exécution de code ou la navigation web est essentielle. Les approches traditionnelles imposaient la contrainte de concevoir et de connecter des interfaces API individuelles pour chaque service, mais l'annonce du MCP (Model Context Protocol) par Anthropic permet désormais de résoudre ce problème de manière standardisée.

Le MCP est un protocole standard qui unifie les spécifications de communication entre les modèles d'IA, les sources de données externes et les outils. Il joue un rôle similaire au port USB (Universal Serial Bus) pour le matériel : il offre un environnement où il suffit de connecter un serveur conforme aux spécifications pour étendre instantanément les fonctionnalités de l'agent.

## Architecture et extensibilité

Dans ce projet, nous avons construit un écosystème d'agents en intégrant divers serveurs MCP tels que Git, Docker, File System, Browser et Shell basés sur le MCP. À l'issue de cette construction, nous exploitons un total de 17 serveurs MCP, réussissant à étendre le nombre d'outils utilisables par l'agent à plus de 117.

Pour résoudre les problèmes de "saturation de la Context Window" et d' "erreurs de sélection d'outils (Tool Selection Error)" qui surviennent avec l'augmentation rapide du nombre d'outils, nous avons conçu la structure hiérarchique suivante :

1.  **Protocol Layer** : Connexion standardisée des outils et des sources de données via MCP.
2.  **Retrieval Layer (ScaleMCP)** : Sélection dynamique d'outils basée sur une recherche hybride.
3.  **Abstraction Layer (LiteLLM)** : Fourniture d'une interface indépendante du fournisseur (Provider) de modèle.
4.  **Memory Layer (mem0 & ChromaDB)** : Stockage de mémoire à long terme pour maintenir le contexte utilisateur.
5.  **Service Layer (FastAPI)** : Fourniture d'un serveur API compatible OpenAI.

## Implémentation clé

### 1. ScaleMCP : Sélection d'outils basée sur la recherche hybride

Lorsque le nombre d'outils devient massif, il devient impossible d'inclure la spécification (Specification) de chaque outil dans le prompt. Pour y remédier, nous avons implémenté ScaleMCP, qui introduit le concept de RAG (Retrieval-Augmented Generation) dans le processus de sélection d'outils.

Une simple recherche sémantique (Semantic Search) repose uniquement sur la similarité sémantique, ce qui peut entraîner l'omission d'outils contenant des mots-clés spécifiques. Pour pallier cela, nous avons appliqué une méthode de recherche hybride (Hybrid Search) combinant 70 % de recherche sémantique et 30 % de recherche par mots-clés (Keyword Search). Cela nous a permis de maintenir une précision de recherche stable, même lorsque le nombre d'outils augmente.

### 2. Abstraction des modèles avec LiteLLM

Afin de s'affranchir de la dépendance (Dependency) envers un modèle spécifique, nous avons utilisé LiteLLM pour abstraire le backend. Cela garantit la flexibilité de remplacer divers moteurs de modèles tels qu'OpenAI, Ollama ou llama.cpp sans modifier le code.

```python
from litellm import completion

# Il est possible de passer instantanément d'OpenAI à un environnement local Ollama 
# en changeant simplement le nom du modèle
# input: {"content": "Bonjour ?", "role": "user"}
# output: Objet de réponse du LLM (conforme aux spécifications OpenAI)
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "Bonjour ?", "role": "user"}]
)
```

### 3. Système de mémoire à long terme (Long-term Memory)

Pour garantir la continuité de l'agent, nous avons construit un système de mémoire combinant mem0 et ChromaDB. Le système extrait le contexte de la conversation et les informations caractéristiques de l'utilisateur pour les stocker dans ChromaDB, une base de données vectorielle (Vector Database), puis reconstruit le contexte pertinent lors d'une requête pour l'injecter dans le prompt. Cela permet d'obtenir des réponses personnalisées reflétant l'historique des tâches passées ou les préférences de l'utilisateur.

## Performance et résultats

Le système construit a été déployé sous forme de serveur API compatible OpenAI basé sur FastAPI. En respectant les spécifications de l'API OpenAI, nous avons assuré une compatibilité permettant d'intégrer immédiatement diverses bibliothèques et frameworks LLM existants sans modification.

| Catégorie | Technologie appliquée | Rôle principal |
| :--- | :--- | :--- |
| **Protocol** | MCP | Standardisation de la connexion outils et données |
| **Search** | Hybrid (Sémantique 70% + Keyword 30%) | Optimisation de la précision de sélection d'outils |
| **Model Interface** | LiteLLM | Flexibilité du remplacement de modèle |
| **Memory** | mem0 + ChromaDB | Stockage du contexte utilisateur et mémoire long terme |
| **Serving** | FastAPI | Fourniture d'une API compatible OpenAI |

## Conclusion

La clé de la construction d'un écosystème d'agents IA réside dans la conception de la flexibilité entre les outils (Tool), la mémoire (Memory) et la transition entre les modèles (Model Agnostic), au-delà de la simple performance du modèle. L'émergence du protocole standard MCP transforme la manière dont les agents interagissent avec le monde extérieur, la rendant plus systématique et évolutive.