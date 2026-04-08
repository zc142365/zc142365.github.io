---
title: "Récapitulatif de mes modèles et datasets sur HuggingFace"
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

# De la quantification de LLM à la distillation de données : pourquoi je publie mes modèles et datasets sur HuggingFace

Ces derniers temps, je suis passionné par l'exécution de LLM (Large Language Models) en environnement local et par leur fine-tuning pour des objectifs spécifiques. Au-delà de la simple utilisation de modèles créés par d'autres, le fait de nettoyer mes propres données et de procéder à la quantification pour les partager m'a permis d'apprendre énormément.

En organisant les modèles et les datasets qui s'accumulent un à un sur mon compte HuggingFace ([Jongsim](https://huggingface.co/Jongsim)), je souhaite laisser une trace de mes réflexions et de mon processus de travail.

---

## 1. Quels modèles ai-je créés ?

Si l'on regarde les modèles que j'ai publiés, ils se divisent principalement en deux branches. L'une est basée sur Llama 3, et l'autre est la série Qwen, qui est très populaire actuellement.

### Série Llama 3
Basé sur Llama 3, j'ai le modèle `Llama-3-MAAL-8B-Instruct`. C'est une version fine-tunée pour un usage spécifique, distribuée en deux formats : EXL2 et GPTQ. J'ai également mis à disposition le modèle Llama 3 70B quantifié en EXL2, destiné aux utilisateurs disposant de GPU haute performance pour des tests.

### Série Qwen 3.5 & Heretic (Focus principal)
En réalité, ce qui suscite le plus de réactions sur mon compte est la série `heretic` basée sur Qwen 3.5. Le modèle `Qwen3.5-35B-A3B-heretic` utilise le modèle Qwen 3.5 MoE (Mixture of Experts) comme base.

Si ces modèles portent les noms "heretic" ou "abliterated", c'est parce que j'ai atténué la "censure" (Censorship) du modèle. Aujourd'hui, beaucoup de modèles cherchent à être tellement "sûrs" que leurs réponses deviennent excessivement scolaires ou évitent certaines questions en disant : "En tant qu'IA, il m'est difficile de répondre". Pour résoudre cela, cette série de modèles utilise l'abliteration (suppression de certains composants de poids induisant des refus) ou un fine-tuning pour permettre des réponses plus libres.

En particulier, la version `Opus-4.6-Distilled` est le résultat d'un effort pour transférer des capacités de raisonnement proches de celles de Claude 3.5/4.6 Opus.

---

## 2. Le monde de la Quantization : EXL2, GGUF, GPTQ

Lors de la création d'un modèle, la question cruciale est : "Sous quel format le distribuer ?". L'enjeu est de trouver l'équilibre entre performance et mémoire.

### GPTQ (Post-Training Quantization)
C'est la méthode utilisée pour `Llama-3-MAAL-8B-Instruct-v0.1-GPTQ`. C'est le format le plus courant pour compresser un modèle autour de 4 bits. Il est facile à implémenter et s'intègre parfaitement avec la bibliothèque `transformers`. Cependant, il est difficile d'ajuster très précisément le nombre de bits.

### GGUF (llama.cpp)
C'est le cas des modèles `Qwen3.5-35B-A3B-heretic-GGUF`. C'est le format utilisé par le projet `llama.cpp`, et il est incontournable pour faire tourner des LLM sur CPU ou sur Apple Silicon (M1/M2/M3). Son efficacité mémoire est impressionnante, et il excelle pour utiliser la RAM système lorsque la VRAM vient à manquer.

### EXL2 (ExLlamaV2)
C'est mon format préféré. Des modèles comme `Qwen2.5-32B-AGI-4.5bpw-exl2` utilisent ce format. Le plus grand avantage de l'EXL2 est la possibilité d'un **"réglage ultra-précis par bit"**.

Alors que le GPTQ se découpe généralement par paliers de 4 bits, l'EXL2 permet de définir le nombre de bits avec des décimales, comme 4.2bpw, 4.5bpw ou 4.7bpw. Si ma VRAM GPU est de 24 Go et que le modèle fait 25 Go, je peux légèrement réduire à 4.7bpw pour obtenir un réglage "All-in-one" parfaitement ajusté.

### bpw (bits per weight) et compromis de performance
D'après mon expérience, plus le bpw diminue, plus l'occupation mémoire chute de manière spectaculaire, mais l'intelligence (Perplexity) baisse également.

- **Moins de 4.0bpw** : Le modèle est léger, mais on remarque qu'il devient "moins intelligent" lors de raisonnements logiques complexes.
- **4.5bpw ~ 5.0bpw** : C'est le "Sweet Spot" que je recommande. La différence de performance perçue par rapport au modèle original est quasi nulle, tout en économisant presque la moitié de la mémoire.
- **Plus de 6.0bpw** : On se rapproche du modèle original (FP16), mais on finit par se demander si cela en vaut vraiment la peine.

---

## 3. Datasets : Distiller l'intelligence de Claude

J'ai consacré autant d'efforts aux datasets qu'aux modèles. Je ne me suis pas contenté de scraper des données sur Internet ; je me suis concentré sur l'apprentissage du "processus de pensée" des modèles les plus performants.

### Dataset Claude Opus Reasoning
La série `claude-opus-4.6-reasoning-12k` est mon travail le plus minutieux. J'ai extrait et organisé le "Chain of Thought" (raisonnement étape par étape) que les modèles de pointe comme Claude 3.5/4.6 Opus affichent lorsqu'ils résolvent un problème.

Il ne s'agit pas seulement de fournir la réponse, mais d'inclure le flux logique expliquant "pourquoi cette conclusion a été atteinte". J'ai divisé cela en versions anglaise (`en`) et coréenne (`ko`), et j'ai effectué un travail de filtrage (`filtered`) pour garantir la qualité.

En entraînant un modèle avec ce dataset, celui-ci n'apprend pas seulement à prédire le mot suivant, mais apprend à "penser en parlant". C'est, selon moi, le secret du succès du modèle `heretic-Opus-4.6-Distilled` en termes de téléchargements.

### Datasets SFT (Supervised Fine-Tuning)
Les datasets `sft-stage1-reasoning` et `sft-stage2-tools` servent à consolider les bases du modèle.
- **Stage 1** : Renforce les capacités de raisonnement logique.
- **Stage 2** : Apprend au modèle à utiliser des outils externes (Tool/Function Calling).

Il est nécessaire de construire ces datasets par étapes pour qu'un modèle puisse dépasser le stade de simple chatbot et agir comme un véritable "agent".

---

## 4. Réactions de la communauté et sens du partage

En conséquence, le modèle `Qwen3.5-35B-A3B-heretic-GGUF` a dépassé les 800 téléchargements, et plusieurs autres modèles comptent des centaines de téléchargements. Je suis particulièrement fier de recevoir des retours sur les modèles `abliterated` disant que "les réponses sont beaucoup plus directes" ou que "la censure n'est plus un frein".

Mes raisons de créer ces modèles et datasets sont claires :
1. **Repousser les limites du LLM local** : Je voulais obtenir des performances de haut niveau sur mon propre ordinateur sans dépendre d'API cloud coûteuses.
2. **Prouver la valeur des données** : Je voulais démontrer que les bons modèles proviennent avant tout de bonnes données.
3. **Contribuer à l'Open Source** : J'espérais que les formats optimisés que j'ai développés (comme l'EXL2) soient réellement utiles à d'autres développeurs.

---

## 5. Conseils pratiques (Quick Start)

Pour ceux qui souhaitent tester mes modèles, voici un petit guide.

### Utiliser un modèle EXL2 (ExLlamaV2)
Pour obtenir les meilleures performances avec un modèle EXL2, vous devez utiliser la bibliothèque `exllamav2`.

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# Configuration du modèle
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# Pour la boucle d'inférence, il est préférable de se référer à la documentation officielle
# https://github.com/turboderp/exllamav2
```

### Utiliser un modèle GGUF (llama.cpp)
Le GGUF est pratique car il peut être exécuté directement depuis le terminal.

```bash
# Exemple d'exécution après build de llama.cpp
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Why is the sky blue?" \
       -n 512 --color
```

### Charger un dataset avec Transformers
Si vous voulez utiliser mes datasets pour votre entraînement, voici comment faire.

```python
from datasets import load_dataset

# Chargement du dataset de raisonnement en coréen
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")
print(dataset['train'][0]['instruction'])
```

---

## Conclusion

Le domaine des LLM évolue extrêmement vite. Le modèle dernier cri d'hier peut devenir obsolète aujourd'hui. Cependant, le "sens" acquis en quantifiant des modèles et en nettoyant des données semble rester constant.

Je compte continuer à enrichir ma page HuggingFace avec des datasets plus précis et des modèles quantifiés plus efficaces. Si vous avez des retours ou des idées lors de votre utilisation, n'hésitez pas à me faire part de vos commentaires. Bonne expérience avec vos LLM locaux !