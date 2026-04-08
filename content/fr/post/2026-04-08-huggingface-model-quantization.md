---
title: "Quantification de modèles LLM et partage de datasets sur HuggingFace"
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

## Présentation

À mesure que le nombre de paramètres des Large Language Models (LLM) augmente, le problème de l'occupation de la mémoire vidéo (VRAM) pour l'inférence en environnement local s'intensifie. Pour y remédier, la technique de Quantization, qui consiste à compresser les poids du modèle vers un nombre de bits plus faible, devient indispensable. Cet article présente le processus de construction de 13 modèles quantifiés et de 8 datasets d'entraînement déployés sur HuggingFace, ainsi que les caractéristiques techniques de chaque format de quantification.

## Caractéristiques techniques par format de quantification

Le format optimal dépendant de l'environnement matériel de l'utilisateur et du moteur d'inférence, nous déployons différents modes de Quantization Method.

### GPTQ et AWQ
**GPTQ (Generative Pre-trained Transformer Quantization)** est une méthode standard de quantification 4-bit qui offre des performances stables via la Post-Training Quantization (PTQ). Sa grande compatibilité avec la bibliothèque `transformers` en fait une option très accessible.
**AWQ (Activation-aware Weight Quantization)** minimise l'erreur de quantification en tenant compte de l'importance des poids. En protégeant les poids critiques basés sur les valeurs d'Activation, il maintient une Perplexity plus faible que le GPTQ et prévient la dégradation de l'intelligence du modèle.

### EXL2 (ExLlamaV2)
**EXL2** est un format destiné aux utilisateurs de l'engine `exllamav2`, caractérisé par sa capacité à ajuster très finement les bits par poids (Bits Per Weight, bpw). Il permet d'optimiser le modèle en fonction de la limite de capacité de la VRAM. Par exemple, lors de la quantification de la série Qwen, des réglages de bits très précis (2.55, 4.2, 4.5, 4.7, 5.0 bpw, etc.) sont proposés pour extraire les performances maximales dans la mémoire disponible.

### GGUF (GPT-Generated Unified Format)
**GGUF** est un format optimisé pour la bibliothèque `llama.cpp`. Il permet une inférence hybride (Hybrid Inference) utilisant un mélange de CPU et de mémoire système (RAM), même dans des environnements où la VRAM du GPU est insuffisante. Il affiche une efficacité particulièrement élevée sur les environnements Mac basés sur Apple Silicon (M1/M2/M3, etc.).

## Construction de modèles quantifiés et modèles spéciaux

### Séries Qwen et Llama-3
La quantification a été effectuée sur les modèles Qwen2.5-32B, 72B et Qwen3.5-35B. Ces modèles possédant une haute densité de paramètres, la dégradation de l'intelligence lors de la quantification a été relativement faible. Pour les modèles Llama-3, ils servent de référence de benchmark pour comparer les performances entre les différents formats de quantification.

### Modèles Abliterated
La série `heretic/abliterated` est conçue pour contrôler la tendance au refus (Refusal tendency) du modèle. En supprimant mathématiquement certains vecteurs (Vector) qui surviennent lorsque le modèle évite de répondre, elle réduit les refus de réponses causés par des contraintes éthiques ou formelles, permettant ainsi de générer des réponses plus intuitives.

## Stratégie de construction des datasets

Pour améliorer les performances des modèles, nous avons construit des datasets selon deux stratégies distinctes.

### Dataset de Distillation
Ce dataset utilise des modèles haute performance tels que Claude 3.5 Opus pour extraire précisément le processus de raisonnement (Reasoning Process). Composé de 12 000 échantillons incluant le coréen et l'anglais, il inclut des processus de pensée étape par étape (Chain-of-Thought, CoT), ce qui l'optimise pour l'apprentissage des capacités de raisonnement logique du modèle.

### Dataset SFT (Supervised Fine-Tuning)
Un dataset SFT à grande échelle a été construit pour renforcer les capacités fondamentales et fonctionnelles du modèle.
- **stage1-reasoning** : Composé de 1.3M (1,3 million) d'échantillons, il se concentre sur l'acquisition des capacités de raisonnement logique de base.
- **stage2-tools** : Composé de 350k (350 000) d'échantillons, il est utilisé pour l'apprentissage de l'appel d'outils externes (Tool Calling) et de l'exécution de fonctions.

## Exemples d'implémentation technique

### 1. Chargement d'un modèle EXL2 avec ExLlamaV2
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

# Chargement de la configuration EXL2 et création de l'instance du modèle
# Chemin du modèle : heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw
config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)

# Input: Config object
# Output: Loaded EXL2 model instance
```

### 2. Exécution d'un modèle GGUF avec llama.cpp
```bash
# Exécution de l'inférence CLI avec un modèle GGUF
# -m: chemin du fichier modèle, -n: nombre de tokens générés
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"

# Input: Prompt string
# Output: Generated text response via CPU/GPU hybrid inference
```

### 3. Chargement d'un modèle GPTQ/AWQ avec Transformers
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# Configuration de chargement du modèle GPTQ
model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)

# Distribution du modèle sur la mémoire GPU disponible via device_map="auto"
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Input: Tokenized text
# Output: Model prediction
```

## Conclusion

Ce projet visait à maximiser l'efficacité de l'exécution des LLM en environnement local en garantissant simultanément la diversité des formats de quantification et la qualité des datasets. En particulier, la fonction de réglage précis du bpw d'EXL2 et les datasets de Distillation basés sur des modèles haute performance contribuent à tirer le meilleur parti des performances du modèle malgré des ressources limitées. À l'avenir, nous prévoyons de poursuivre le déploiement de modèles via des réglages de bits encore plus fins et des mises à jour de datasets à grande échelle.