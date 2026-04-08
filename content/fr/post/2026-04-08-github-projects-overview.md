---
title: "Récapitulatif de mes projets GitHub : Mon portfolio Open Source"
date: 2026-04-08T15:06:23+09:00
draft: false
tags:
  - GitHub
  - OpenSource
  - Portfolio
  - Python
  - TypeScript
categories:
  - Portfolio
---

# Retour sur mon historique GitHub : traces de tâtonnements et de défis

Parfois, en regardant ma contribution graph sur GitHub, je ressens un mélange d'émotions. Pour certains, ce n'est qu'un ensemble de points verts, mais pour moi, c'est un journal intime qui retrace les technologies sur lesquelles j'ai passé des nuits blanches et les problèmes que j'ai tenté de résoudre.

Aujourd'hui, je souhaite parcourir les projets présents sur mon GitHub pour documenter pourquoi je les ai créés et ce que j'ai appris au cours de ce processus.

---

## 1. IA et LLM : Le voyage pour s'approprier les modèles

Récemment, 80 % de mes intérêts se sont portés sur l'IA, et plus particulièrement sur les LLM (Large Language Models). Au-delà de la simple utilisation d'API, j'ai trouvé un réel plaisir à manipuler et à optimiser les modèles directement.

### Local-LLM-Finetune-Journey
Ce projet est l'essence même de mon apprentissage en IA. Il ne s'agissait pas simplement de "faire tourner un modèle", mais de répondre à la question : **"Comment puis-je faire tourner efficacement mon propre modèle de code dans mon environnement local ?"**

Basé sur le modèle Qwen2.5 32B Coder, j'ai documenté le processus de "Llamafication" et l'application de QDora (Orpo, Hermes) pour le fine-tuning. J'ai terminé par une quantification GPTQ INT4, une étape qui m'a permis de naviguer sur la ligne de crête entre performance du modèle et capacité de stockage. C'est un projet où j'ai pris conscience de l'importance cruciale de l'optimisation pour que le modèle fonctionne sans latence sur mon propre matériel.

### qwen-image-diffusers-patch
En étudiant les LLM, on se heurte parfois aux limites des bibliothèques elles-mêmes. En utilisant le package `diffusers`, j'ai rencontré des goulots d'étranglement liés à des problèmes de chemins spécifiques ou à la logique de chargement. Je ne pouvais pas me contenter d'attendre une mise à jour de la bibliothèque. J'ai donc choisi d'appliquer un patch directement dans des fichiers comme `pipeline_loading_utils.py`.

Cette expérience m'a fait réaliser que "une bibliothèque n'est pas une boîte noire, mais un ensemble de code que l'on peut ouvrir et modifier à tout moment". Si j'ai publié ce patch sur GitHub, c'est pour que ma solution puisse aider ceux qui, comme moi, se cassent la tête sur le même problème.

### yolo-ollama-flet-gui
Les modèles d'IA sont puissants, mais taper des commandes dans un terminal peut être une barrière pour les utilisateurs finaux ou les collaborateurs. J'ai donc utilisé la bibliothèque Python `Flet` pour créer une interface graphique (GUI) permettant de contrôler YOLO et Ollama. C'était une expérience concrète de "transformation de la technologie en expérience utilisateur (UX)", en permettant d'exécuter des processus complexes en quelques clics.

---

## 2. Infrastructure et DevOps : Automatisation et personnalisation de la gestion

En matière d'infrastructure, la question centrale est : "Comment gérer sans erreur et avec facilité ?"

### portainer-fork : Pourquoi avoir fait un Fork ?
Ce projet reflète ma philosophie de gestion d'infrastructure. Portainer, l'interface de gestion pour Docker et Kubernetes, est un outil formidable. Cependant, j'ai réalisé que j'avais besoin de personnalisations spécifiques pour certains environnements.

J'ai ressenti le besoin d'avoir une interface moins lourde ou capable d'afficher d'un coup d'œil certains workflows que j'utilise fréquemment. Plutôt que de simplement l'utiliser, j'ai effectué un Fork pour personnaliser l'UI en utilisant TypeScript et Go. L'expérience de modifier un projet Open Source pour l'adapter à mes besoins a été d'une aide immense pour comprendre profondément l'écosystème existant.

### CF_Service_Infra & CM_ott_Dockerfile
L'importance de l'IaC (Infrastructure as Code) ne peut être ignorée. En travaillant sur un projet de construction d'infrastructure cloud privé via `AWS CloudFormation`, j'ai compris à quel point la gestion manuelle via la console était risquée.

De plus, en rédigeant moi-même les `Dockerfile` pour le déploiement de projets Spring Boot, j'ai posé les bases de l'allègement des images de conteneurs et de l'automatisation des pipelines de déploiement. J'ai réalisé que l'infrastructure n'est pas quelque chose que l'on construit une fois pour toutes, mais un "organisme vivant" qu'il faut gérer et automatiser continuellement.

### Easy-GPU-PV-KoreanGuide
C'est un projet un peu particulier : configurer le GPU Paravirtualization (GPU-PV) dans un environnement Windows Hyper-V est extrêmement complexe. Comme la documentation disponible est presque exclusivement en anglais, j'ai préparé un guide accompagné de scripts PowerShell pour les utilisateurs coréens. Cela m'a appris que l'amélioration de l'accessibilité de l'information est un rôle clé du développeur, au-delà de la simple solution technique.

---

## 3. Automatisation et Utilitaires : L'habitude de ne pas tolérer l'inconfort

En développant, on finit toujours par se dire : "Ah, c'est pénible de devoir refaire ça à chaque fois". Je ne laisse pas ces moments passer sans les transformer en code.

- **product_url_crawler** : Pour éviter de copier manuellement des URL sur chaque site, j'ai créé un crawler avec Selenium. C'est une simple automatisation, mais l'impact sur l'efficacité de la collecte de données est flagrant.
- **keyboard_mouse_listener** : En utilisant `pynput` en Python, j'ai créé un listener pour détecter les événements système. Cela m'a permis de découvrir la programmation système en contrôlant les entrées au niveau de l'OS.
- **SimpleVirtualBackground** : Un projet combinant Python et Electron. En utilisant UnityCaptureFilter, j'ai implémenté une fonctionnalité permettant de créer une webcam virtuelle et de modifier les trames vidéo en temps réel pour changer l'arrière-plan. Une tentative intéressante de combiner Computer Vision et développement d'applications desktop.

---

## Pourquoi publier son code sur GitHub ? (Open Source & Documentation)

En regardant mes projets, beaucoup ne sont pas parfaits. Il y a des dépôts de test comme `bun_test_web` pour étudier un nouveau runtime, ou des dépôts de notes comme `V_lang_learn` pour apprendre un nouveau langage.

Pourtant, je publie tout sur GitHub pour trois raisons :

1.  **Documentation :** Pour pouvoir revenir sur mes réflexions plus tard. Souvent, je ne me rappelle plus pourquoi j'ai écrit le code de cette façon il y a six mois.
2.  **Contribution :** Mes tâtonnements (comme pour `qwen-image-diffusers-patch`) peuvent devenir un raccourci pour quelqu'un d'autre. L'esprit Open Source ne nécessite pas de grands gestes ; cela commence par le partage de petites astuces.
3.  **Croissance :** Publier son code signifie se montrer aux autres, ce qui impose naturellement d'écrire un code plus propre et de rédiger des README plus structurés.

## Conclusion

Mon GitHub est toujours en pleine croissance. Certains jours, je lutte avec des modèles d'IA, d'autres, je galère avec des configurations d'infrastructure, mais j'ai la conviction que tout ce processus me rend meilleur développeur.

À l'avenir, je compte continuer à ne jamais cesser de poser la question "Pourquoi ?", à résoudre les inconforts par le code et à documenter systématiquement ce parcours. Je suis déjà impatient de voir quels projets rempliront mon prochain graphique de contributions.