---
title: "Récapitulatif de mes projets GitHub : Portfolio Open Source"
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

# Archives de projets GitHub : Registre de défis techniques et de résolution de problèmes

Un dépôt GitHub est bien plus qu'un simple stockage de code ; c'est un registre du processus d'ingénierie mené pour définir et résoudre des problèmes techniques spécifiques. Dans cet article, je présente l'architecture technique et les détails d'implémentation de mes principaux projets, centrés sur l'optimisation des LLM (Large Language Model), l'automatisation de l'infrastructure et le développement d'utilitaires système.

## 1. IA et LLM : Optimisation de modèles et personnalisation de bibliothèques

Le cœur de mes projets récents se concentre sur l'exécution locale des LLM et la maximisation de l'efficacité de l'inférence. Cela va au-delà du simple appel d'API, incluant le contrôle direct des poids du modèle et la modification de la logique interne des bibliothèques.

### Local-LLM-Finetune-Journey : Quantification et Fine-tuning de modèles
Ce projet vise à construire un pipeline d'optimisation pour exécuter des modèles de codage haute performance dans des ressources matérielles limitées.

*   **Base Model** : Qwen2.5 32B Coder
*   **Processus d'optimisation** :
    1.  **Llamafied** : Conversion de l'architecture du modèle pour la rendre compatible avec la structure Llama.
    2.  **QDora (Orpo, Hermes)** : Amélioration des performances sur des domaines spécifiques via le Fine-tuning basé sur des datasets.
    3.  **Quantization** : Application de l'algorithme GPTQ (Generalized Post-Training Quantization) pour une quantification en précision INT4.
*   **Résultat** : J'ai trouvé le point d'équilibre optimal en réduisant la taille des paramètres du modèle pour abaisser l'occupation de la VRAM (Video RAM) tout en minimisant la perte de performance d'inférence (Perplexity).

### qwen-image-diffusers-patch : Patch de bibliothèque Open Source
Un projet visant à résoudre les erreurs de référence de chemin et les goulots d'étranglement de la logique de chargement survenant lors de l'utilisation de la bibliothèque `diffusers`.

*   **Définition du problème** : Dans certains environnements, la logique de chargement de fichiers dans `pipeline_loading_utils.py` génère des exceptions ou provoque des I/O inefficaces.
*   **Solution** : J'ai appliqué un patch en analysant directement le code source de la bibliothèque pour modifier la logique.
*   **Importance** : J'ai adopté une approche d'ingénierie consistant à ne pas considérer les bibliothèques externes comme des boîtes noires, mais à modifier directement leur implémentation interne pour résoudre les erreurs au runtime.

### yolo-ollama-flet-gui : Interface de contrôle de modèles d'IA
Pour abaisser la barrière à l'entrée de l'environnement CLI (Command Line Interface), j'ai implémenté une GUI (Graphical User Interface) basée sur Python.

*   **Stack** : Python, Flet (framework basé sur Flutter)
*   **Logique de base** : Contrôle des modèles de détection d'objets YOLO (You Only Look Once) et du moteur LLM Ollama en backend, avec visualisation de l'exécution du modèle et des résultats selon les entrées de l'utilisateur.
*   **Objectif** : L'accent a été mis sur l'amélioration de l'expérience utilisateur (UX) en important la complexité technique.

## 2. Infrastructure & DevOps : IaC et automatisation de la gestion

La clé de la gestion d'infrastructure est de prévenir l'erreur humaine et d'assurer la reproductibilité en gérant toutes les configurations sous forme de code.

### portainer-fork : Optimisation du workflow via la personnalisation de l'UI
Un projet de fork pour étendre les fonctionnalités de Portainer, un outil de gestion Docker et Kubernetes.

*   **Stack technique** : TypeScript, Go
*   **Objectif d'implémentation** : J'ai modifié directement le code source pour réduire l'overhead de l'UI existante et implémenter un tableau de bord et un workflow optimisés pour des environnements opérationnels spécifiques.
*   **Effet d'apprentissage** : J'ai acquis la capacité d'analyser l'architecture de projets open source et de contribuer (Contribution) à des bases de code de grande envergure.

### IaC et optimisation de conteneurs (CF_Service_Infra & CM_ott_Dockerfile)
Projets visant à automatiser la construction d'infrastructure et à améliorer l'efficacité du déploiement.

*   **AWS CloudFormation** : Définition déclarative (Declarative) de l'infrastructure cloud privée pour maintenir la cohérence de l'infrastructure.
*   **Dockerfile Optimization** : Lors de la rédaction de Dockerfiles pour le déploiement d'applications Spring Boot, j'ai appliqué le Multi-stage Build pour alléger la taille de l'image finale et renforcer la sécurité.

### Easy-GPU-PV-KoreanGuide : Automatisation de la configuration système
Automatisation du processus complexe de configuration du GPU Paravirtualization (GPU-PV) dans un environnement Windows Hyper-V.

*   **Méthode d'implémentation** : Rédaction de scripts PowerShell pour permettre l'exécution de processus de registre et de configuration complexes via une commande unique.
*   **Valeur** : Amélioration de l'accessibilité de la documentation technique et réduction du temps de mise en place de l'environnement en minimisant les tâches manuelles.

## 3. Automation & Utilities : Codification des tâches répétitives

Je me suis concentré sur l'augmentation de la productivité en automatisant les tâches répétitives survenant lors des processus de développement et d'exploitation.

| Nom du projet | Stack technique | Fonctionnalités principales et implémentation |
| :--- | :--- | :--- |
| `product_url_crawler` | Python, Selenium | Collecte et extraction de données d'URL via l'automatisation du navigateur web |
| `keyboard_mouse_listener` | Python, pynput | Implémentation d'un listener système détectant les événements d'entrée au niveau de l'OS |
| `SimpleVirtualBackground` | Python, Electron, UnityCaptureFilter | Application de bureau traitant les arrière-plans vidéo en temps réel en capturant des frames de webcam virtuelle |

## Conclusion : Un registre pour une ingénierie durable

La gestion de dépôts GitHub dépasse le simple fait de télécharger du code ; elle inclut des activités stratégiques sous trois angles :

1.  **Documentation** : Enregistrer les raisons des décisions passées pour prévenir la dette technique et améliorer la maintenabilité.
2.  **Contribution** : Partager les problèmes résolus en tant qu'open source pour réduire le coût de résolution des problèmes de la communauté.
3.  **Growth** : Imposer la qualité du code par la publication, et cultiver les compétences de communication technique grâce à la rédaction systématique de README.

Cet archive servira de fondation pour les futurs défis techniques et sera étendue par des mises à jour continues.