---
title: "Quantifier des modèles LLM et partage de datasets sur HuggingFace"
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

Ces derniers temps, je suis passionné par l'idée de faire tourner des LLM (Large Language Models) en local. Plus le modèle est grand, plus la pression sur la VRAM est forte. Pour résoudre ce problème, j'ai expérimenté diverses méthodes, et sans m'en rendre compte, j'ai fini par uploader 13 modèles et 8 datasets sur HuggingFace. Au départ, je les ai créés pour mon propre usage, mais voir le nombre de téléchargements augmenter est très gratifiant. J'ai donc décidé d'écrire cet article pour partager ce que j'ai appris durant ce processus.

### Quel format de quantification choisir ?

Lors de l'upload des modèles, ma principale préoccupation a été le format de quantification. Comme chaque format possède des avantages et des inconvénients très marqués, j'ai préparé plusieurs versions pour que les utilisateurs puissent choisir celle qui convient à leur situation.

Tout d'abord, **GPTQ** est l'approche la plus classique. C'est un peu le standard de la quantification 4bit ; il est très stable et facile d'accès car il peut être chargé directement via la bibliothèque `transformers`. **AWQ**, quant à lui, quantifie en tenant compte de l'importance des poids, ce qui a tendance à offrir de meilleures performances (Perplexity) que GPTQ. Je l'ai donc choisi lorsque je voulais préserver au maximum l'intelligence du modèle.

Cependant, pour les utilisateurs locaux, je pense que **EXL2** et **GGUF** sont les plus importants.

**EXL2** est un format destiné aux utilisateurs de `exllamav2`, et c'est une véritable pépite. Son plus grand avantage est la possibilité de régler très précisément le bpw (bits per weight). Si je me dis : "Tiens, ça devrait passer jusqu'à 4.5bpw avec ma VRAM", je peux utiliser exactement cette valeur. Lors de la quantification de la série Qwen, j'ai proposé des paliers très fins comme 2.55, 4.2, 4.5, 4.7, 5.0bpw. C'est idéal pour les utilisateurs qui veulent tirer le maximum de performances en frôlant la limite de leur VRAM.

**GGUF** est le format indispensable pour les utilisateurs de `llama.cpp`. Sa force majeure est de permettre un fonctionnement hybride (CPU + RAM) même si la VRAM du GPU est insuffisante. Pour les utilisateurs de MacBook (Apple Silicon) ou ceux disposant de configurations graphiques limitées, GGUF est pratiquement la seule alternative viable.

### Les modèles quantifiés : Qwen et Llama-3

Le cœur de mon travail a porté sur la **série Qwen**. J'ai quantifié et uploadé Qwen2.5-32B, 72B, ainsi que le récent Qwen3.5-35B. Comme les modèles Qwen sont intrinsèquement très intelligents, la perte d'intelligence après quantification est moins perceptible que prévu. Le plaisir de faire tourner le modèle 72B en EXL2 avec un bpw optimisé est... indescriptible, il faut le tester soi-même.

Les modèles **Llama-3** ne sont pas en reste. La série Llama bénéficie de tellement de références qu'il est très facile de comparer les résultats de quantification.

J'ai aussi uploadé quelque chose d'un peu particulier : la série `heretic/abliterated`. Ce sont des modèles dont on a supprimé la tendance au "refus" (refusal). Vous avez déjà remarqué que parfois, quand on pose une question à un LLM, il esquive en disant "En tant qu'IA, il m'est difficile de répondre..." ou "Pour des raisons éthiques..." ? Ces modèles utilisent une approche mathématique pour supprimer les vecteurs causant ces réactions de refus, permettant ainsi des réponses plus directes et honnêtes. D'un point de vue pratique, la conversation est beaucoup plus fluide.

### Construction de datasets : Distillation et SFT

Je n'ai pas seulement uploadé des modèles ; j'ai aussi consacré beaucoup d'efforts à la création de datasets pour l'entraînement.

Le projet qui m'a demandé le plus de soin est le **dataset de Distillation**. En utilisant des modèles de type Claude 3.5 Opus (ou équivalent performance 4.6), j'ai extrait des processus de raisonnement (reasoning) très sophistiqués. J'ai créé un total de 12k échantillons mélangeant le coréen et l'anglais, en incluant des étapes de pensée structurées pour que le modèle apprenne "comment réfléchir". J'ai constaté qu'en entraînant un modèle avec ces données, sa capacité logique s'améliorait de manière flagrante.

En complément, j'ai construit des datasets de SFT (Supervised Fine-Tuning) à grande échelle :
- `stage1-reasoning` : Environ 1.3M d'échantillons, concentrés sur l'acquisition des capacités de raisonnement de base.
- `stage2-tools` : 350k échantillons, destinés à apprendre au modèle à manipuler des outils externes (Tool calling).

### Expérience locale et conclusion

Au fond, tout cela a commencé par une frustration personnelle : "Comment puis-je faire tourner ces énormes modèles confortablement sur mon propre ordinateur ?" En quantifiant moi-même et en testant en local, j'ai trouvé très amusant de surveiller l'utilisation de la VRAM tout en ajustant le bpw avec EXL2. Il y a une grande satisfaction à charger un modèle qui remplit exactement la mémoire de son GPU et à voir le texte défiler.

Depuis l'upload sur HuggingFace, je surveille les réactions de la communauté. Voir le nombre de téléchargements grimper me fait réaliser que les modèles et datasets que j'ai créés avec tant d'efforts sont réellement utiles à quelqu'un. Comme beaucoup de gens recherchent des modèles EXL2 avec des réglages de bpw spécifiques, j'envisage de déployer des modèles avec des configurations de bits encore plus fines à l'avenir.

Si vous avez testé mes modèles ou mes datasets, n'hésitez pas à me faire part de vos retours via les commentaires ou les Issues. Profitez bien de votre expérience avec les LLM en local !

---

**Documentation officielle et exemples d'utilisation**

**1. Exemple d'utilisation ExLlamaV2 (Chargement d'un modèle EXL2)**
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)
```

**2. Exemple d'utilisation llama.cpp (Exécution d'un modèle GGUF)**
```bash
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"
```

**3. Exemple d'utilisation Transformers (Chargement d'un modèle GPTQ/AWQ)**
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")