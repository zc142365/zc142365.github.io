---
title: "Récapitulatif de mes modèles et datasets HuggingFace"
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

# De la quantification de LLM à la distillation de données : Archives de modèles et datasets HuggingFace

Ce blog technique présente de manière structurée les objectifs de construction, les stratégies de Quantization et les processus de distillation de données pour les divers Large Language Models (LLM) et datasets téléchargés sur le compte HuggingFace (https://huggingface.co/Jongsim).

## 1. Line-up de modèles et caractéristiques d'architecture

Les modèles téléchargés se divisent principalement en modèles basés sur Llama 3 et en la série Qwen. Chaque modèle possède des Weights optimisés pour des objectifs spécifiques.

### Série Llama 3
Le modèle `Llama-3-MAAL-8B-Instruct` est un modèle ayant subi un Fine-tuning pour l'exécution de tâches spécifiques. Il est déployé aux formats GPTQ (Post-Training Quantization) et EXL2 (ExLlamaV2) afin de permettre un choix selon l'environnement de l'utilisateur. De plus, une version EXL2 du modèle Llama 3 70B est incluse pour les tests dans des environnements dotés de GPU haute performance (VRAM de 80 Go ou plus).

### Séries Qwen 3.5 & Heretic
La série `heretic`, qui présente la plus grande utilité, repose sur l'architecture Qwen 3.5 MoE (Mixture of Experts).

* **Technique d'Abliteration (suppression des composants de refus)** : Pour atténuer la censure excessive du modèle, une technique consistant à supprimer certains composants induisant des réactions de refus dans l'espace des poids (Weight Space) a été appliquée. Cela permet au modèle de réduire les réponses évasives telles que "En tant qu'IA, il m'est difficile de répondre" et de générer des réponses plus libres et intuitives.
* **Opus-4.6-Distilled** : Un modèle appliquant la technique de Knowledge Distillation pour transférer les capacités de raisonnement des modèles Claude 3.5/4.6 Opus.

## 2. Comparaison technique par format de Quantization

Lors du déploiement des modèles, trois formats principaux sont utilisés pour trouver l'équilibre optimal entre l'empreinte mémoire (Memory Footprint) et les performances d'inférence (Inference Performance).

### GPTQ (Post-Training Quantization)
Il offre la meilleure compatibilité avec la bibliothèque `transformers` et est optimisé pour la compression par paliers de 4 bits. Son implémentation étant standardisée, il est utilisable de manière polyvalente, mais présente la caractéristique d'être difficile à ajuster finement au niveau du nombre de bits (Bit).

### GGUF (llama.cpp)
Format utilisé par le framework `llama.cpp`, il affiche une grande efficacité pour l'inférence CPU et les environnements Apple Silicon (M1/M2/M3). Grâce à la technologie de Memory Mapping (mmap), il possède une excellente capacité à utiliser la RAM du système en cas de manque de VRAM.

### EXL2 (ExLlamaV2)
C'est le format permettant le contrôle le plus précis dans un environnement GPU. Le cœur d'EXL2 réside dans son **contrôle granulaire du débit binaire (Fractional Bit-rate Control)**.

* **Précision des bits** : Contrairement à GPTQ qui utilise des bits entiers, EXL2 supporte des configurations de bits par poids (bits per weight, bpw) décimales, telles que 4.2bpw, 4.5bpw ou 4.7bpw.
* **Optimisation de la VRAM** : Par exemple, dans un environnement disposant de 24 Go de VRAM, si la taille du modèle est de 25 Go, il est possible d'ajuster finement le bpw de 4.7 à 4.5 pour charger entièrement le modèle dans la VRAM (All-in-one loading).

### Analyse du compromis (Trade-off) de performance selon le bpw

| Plage de bpw | Efficacité mémoire | Performance d'inférence (Perplexity) | Usage recommandé |
| :--- | :--- | :--- | :--- |
| **Inférieur à 4.0** | Très élevée | Dégradation rapide des performances | Tests sur appareils basse configuration |
| **4.5 ~ 5.0** | Élevée | Différence minime par rapport à l'original (FP16) | **Le Sweet Spot optimal** |
| **Supérieur à 6.0** | Faible | Presque identique à l'original | Recherche de haute précision et benchmarks |

## 3. Construction de Datasets : Distillation des capacités de raisonnement

L'intelligence d'un modèle est directement liée à la qualité des données d'entraînement. L'accent a été mis non pas sur la simple collecte de texte, mais sur l'apprentissage du processus de pensée des modèles de haute performance.

### Dataset Claude Opus Reasoning
La série `claude-opus-4.6-reasoning-12k` a été construite en extrayant le **processus de pensée étape par étape (Chain of Thought, CoT)** des modèles de pointe.

1. **Extraction de données** : Capture du flux logique généré par Claude 3.5/4.6 Opus lors de la résolution de problèmes complexes.
2. **Séparation par langue** : Constitution de datasets indépendants pour l'anglais (`en`) et le coréen (`ko`).
3. **Filtrage (Filtering)** : Processus de nettoyage pour éliminer les données présentant des sauts logiques ou une qualité insuffisante.

Les modèles entraînés avec ce dataset acquièrent la capacité de générer des réponses basées sur des relations de causalité logique, dépassant la simple prédiction de mots.

### Configuration par étapes du SFT (Supervised Fine-Tuning)
Pour renforcer les fonctions d'Agent du modèle, des datasets SFT sont construits par étapes.

* **Stage 1 (Reasoning)** : Renforcement du raisonnement logique et de la capacité de résolution de problèmes.
* **Stage 2 (Tools)** : Apprentissage de l'appel de fonctions (Function Calling) et de l'utilisation d'outils externes.

## 4. Guide d'utilisation pratique (Quick Start)

### Inférence de modèle EXL2 (ExLlamaV2)
Les modèles EXL2 se chargent en utilisant la bibliothèque `exllamav2`.

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# Chargement du chemin du modèle et de la configuration
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# Exécution du processus d'inférence
# Pour l'implémentation détaillée, se référer à la documentation officielle (https://github.com/turboderp/exllamav2)
```

### Exécution de modèle GGUF (llama.cpp)
Peut être exécuté immédiatement via `llama.cpp` dans un environnement terminal.

```bash
# Exemple d'exécution d'un modèle GGUF
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Explain the concept of quantum entanglement." \
       -n 512 --color
```

**Exemple d'entrée/sortie :**
* **Input**: `Explain the concept of quantum entanglement.`
* **Output**: (Sortie de l'explication logique du modèle)

### Chargement de Dataset (HuggingFace Datasets)
Les datasets construits peuvent être immédiatement utilisés pour l'entraînement via la bibliothèque `datasets`.

```python
from datasets import load_dataset

# Chargement du dataset de raisonnement en coréen
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")

# Vérification d'un échantillon de données
print(f"Instruction: {dataset['train'][0]['instruction']}")
print(f"Response: {dataset['train'][0]['response']}")
```

**Exemple de sortie :**
```text
Instruction: [Problème mathématique ou quiz logique]
Response: [Réponse incluant le processus de pensée étape par étape (CoT)]
```

## 5. Conclusion

Pour répondre à la vitesse d'évolution de la technologie LLM, l'optimisation de la quantification et la construction de datasets de haute qualité sont essentielles. Les modèles et datasets de ce dépôt visent à maximiser l'utilité des LLM dans les environnements locaux et à déployer efficacement les capacités de raisonnement des modèles haute performance. Des mises à jour régulières permettront de partager des architectures de modèles toujours plus optimisées.