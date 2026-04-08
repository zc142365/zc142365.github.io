---
title: "Hébergement de LLM en local : Construire votre propre serveur IA avec llama.cpp"
date: 2026-04-08T14:37:42+09:00
draft: false
tags:
  - LLM
  - llama.cpp
  - Gemma
  - GGUF
  - AI
categories:
  - AI/ML
---

Ces derniers temps, en utilisant des LLM (Large Language Models), on réalise que les coûts d'API peuvent devenir impressionnants. Surtout lorsqu'on effectue un grand nombre d'appels à des modèles haute performance comme GPT-4, la facture mensuelle peut être un choc. De plus, dans le cadre du travail ou de projets personnels, on hésite parfois à envoyer des données sensibles vers des serveurs externes pour des raisons de sécurité. Il y a aussi des moments où l'on doit travailler sans connexion internet. J'ai donc décidé d'utiliser mes propres ressources informatiques pour faire tourner les modèles localement.

L'outil que j'ai choisi en premier était `llama.cpp`. C'est un projet devenu presque un standard pour ceux qui veulent faire tourner des LLM en local, et comme il est écrit en C/C++, il est extrêmement léger et rapide. La fonctionnalité `llama-server` s'est avérée particulièrement utile. En l'exécutant, un serveur local se lance et, étonnamment, il fournit des endpoints compatibles avec la spécification de l'API OpenAI. Cela signifie qu'il suffit de modifier le `base_url` dans votre code utilisant déjà l'SDK OpenAI pour pouvoir l'utiliser tel quel.

Avant de lancer le serveur, il faut préparer le fichier du modèle, et c'est là que j'ai découvert le format `GGUF`. C'est le format de fichier utilisé dans l'écosystème `llama.cpp`, et son cœur réside dans la quantification (Quantization). Il s'agit d'une technique qui réduit la taille du modèle en compressant ses poids sur un nombre réduit de bits. Par exemple, un modèle quantifié en Q4 (4 bits) est très léger et consomme peu de mémoire, mais on peut ressentir une légère baisse d'intelligence par rapport à l'original. À l'inverse, le Q8 (8 bits) est si précis qu'il ne présente presque aucune différence avec l'original, mais il consomme beaucoup plus de VRAM. D'après mes tests, la clé est de trouver le bon équilibre (trade-off) entre performance et mémoire. Lorsque je voulais faire un compromis raisonnable, l'utilisation de modèles de quantification intermédiaire comme Q4_K_M était la solution la plus logique.

Le modèle que j'ai testé cette fois-ci était Gemma-4-26B. Comme la taille du modèle était assez conséquente, je l'ai lancé avec enthousiasme, mais les exigences en VRAM étaient effectivement de taille. Même avec un modèle quantifié, un modèle de 26B est difficile à faire tourner sans un GPU haut de gamme. En pratique, la vitesse de génération n'était pas extrêmement rapide, mais en voyant le texte s'afficher caractère par caractère, j'ai été convaincu que c'était utilisable au quotidien.

Cependant, lorsque le modèle ne répondait pas exactement selon mes intentions, un fine-tuning devenait nécessaire. C'est là qu'est intervenu `Unsloth`, tel un sauveur. Il est très attrayant car il est 2 à 5 fois plus rapide que la méthode Hugging Face classique et réduit la consommation de VRAM de 70 %. En testant l'entraînement avec Unsloth, j'ai pu constater que l'apprentissage se déroulait sans accroc, même avec des configurations qui provoquaient auparavant des erreurs de mémoire (OOM).

En me référant au code de référence fourni dans la documentation officielle d'Unsloth, le processus de chargement du modèle et de préparation de l'entraînement était le suivant :

```python
from unsloth import FastLanguageModel
import torch

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = "unsloth/gemma-4-26b-bnb-4bit",
    max_seq_length = 2048,
    load_in_4bit = True,
)

model = FastLanguageModel.get_peft_model(
    model,
    r = 16,
    target_modules = ["q_proj", "k_proj", "v_proj", "o_proj",
                      "gate_proj", "up_proj", "down_proj",],
    lora_alpha = 16,
    lora_dropout = 0,
    bias = "none",
    use_gradient_checkpointing = "unsloth",
    random_state = 3407,
)
```

Une fois le modèle entraîné, il suffit de le convertir à nouveau au format GGUF et de le charger dans `llama-server` pour obtenir votre propre serveur LLM personnalisé.

J'intègre désormais ce serveur local directement dans mon flux de travail réel. Par exemple, j'ai créé un script qui effectue automatiquement la traduction en anglais après la rédaction d'un article de blog ; c'est très pratique de pouvoir le lancer sans se soucier des coûts d'API. J'ai également développé un outil d'automatisation qui envoie mon code au serveur local pour une revue de code. Le fait que tout soit traité dans mon environnement local, sans crainte de fuite de code vers l'extérieur, apporte une grande tranquillité d'esprit.

Au début, construire un LLM local semblait intimidant, mais en combinant des outils puissants comme `llama.cpp` et `Unsloth`, j'ai pu créer mon propre environnement d'IA bien plus facilement que prévu. À l'avenir, à mesure que les modèles deviendront plus légers et que les techniques d'optimisation progresseront, il sera possible de construire des agents IA personnels encore plus puissants sans dépendre du cloud.