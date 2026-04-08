---
title: "Mise en œuvre de utterances, un système de commentaires basé sur GitHub Issues pour mon blog"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - utterances
  - GitHub
  - Comments
  - Blog
  - Hugo
categories:
  - Web
---

## Présentation

Lors de la gestion d'un blog utilisant un Static Site Generator (SSG), l'introduction d'un système de commentaires (Comment System) pour l'interaction avec les lecteurs est un défi majeur. Que l'on construise sa propre Database ou que l'on intègre un service externe, il est crucial de choisir une solution capable de gérer efficacement les données tout en minimisant la dégradation des performances (Performance) du site.

Dans cet article, nous décrivons l'architecture, la méthode d'implémentation et les principales options de configuration de **utterances**, un système de commentaires open source qui utilise GitHub Issues comme dépôt de données.

## Choix du système de commentaires et comparaison

Après avoir comparé et analysé les services de commentaires commerciaux existants et les alternatives open source, nous avons choisi utterances sur la base des critères techniques suivants :

1.  **Disqus** : Possède la plus grande notoriété, mais peut affecter le temps de chargement initial (Initial Load Time) en raison de la présence de publicités (Advertisement) et du chargement de scripts lourds.
2.  **giscus** : Fonctionne via l'API GitHub Discussions ; il offre une plus grande extensibilité qu'utterances, mais le processus de configuration peut être relativement complexe.
3.  **utterances** : Fonctionne sur la base de GitHub Issues et utilise directement l'infrastructure de GitHub sans nécessiter d'infrastructure serveur supplémentaire. C'est le choix optimal pour maintenir la "légèreté (Lightweight)", valeur fondamentale des SSG.

| Critère de comparaison | Disqus | giscus | utterances |
| :--- | :--- | :--- | :--- |
| **Dépôt de données** | Base de données propre | GitHub Discussions | GitHub Issues |
| **Présence de publicités** | Oui (version gratuite) | Non | Non |
| **Consommation de ressources** | Élevée | Moyenne | Faible |
| **Méthode d'authentification** | Compte propre / Social login | Connexion GitHub | Connexion GitHub |

## Architecture et principe de fonctionnement

utterances est un script côté client qui fonctionne en utilisant l'API REST de GitHub.

1.  **Stockage des données** : Les commentaires rédigés par les utilisateurs sont créés et stockés sous forme d'Issues dans le GitHub Repository spécifié.
2.  **Mécanisme d'identification** : Un Issue unique est identifié en fonction du chemin d'URL (Pathname) de chaque article. Cela permet de créer un espace de commentaires indépendant pour chaque article.
3.  **Processus d'authentification** : Les utilisateurs rédigent des commentaires après une authentification OAuth via leur compte GitHub. Cela offre l'avantage de pouvoir omettre les procédures d'inscription séparées dans un environnement de blog axé sur les développeurs.

## Implémentation et configuration

### 1. Installation de l'application GitHub et configuration des permissions
Tout d'abord, vous devez installer l'application GitHub pour accorder les permissions d'accès (Access Permission) au repository concerné. Lors de ce processus, les permissions de lecture et d'écriture pour `Issues` doivent impérativement être incluses.

### 2. Insertion du script client
Insérez le script suivant à l'endroit où les commentaires doivent s'afficher dans le fichier de layout de votre thème Hugo (par exemple, `layouts/_default/single.html`).

```html
<!-- Configuration du script du système de commentaires utterances -->
<script src="https://utteranc.es/client.js"
        repo="username/repo-name"       <!-- Nom d'utilisateur GitHub/Nom du repo -->
        issue-term="pathname"           <!-- Critère d'identification de l'issue (utilise le chemin URL) -->
        redirect-to="https://username.github.io" <!-- URL de redirection -->
        theme="auto"                    <!-- Configuration du thème (auto : synchronisé avec les paramètres système) -->
        mappings="pathname"             <!-- Méthode de mapping -->
        action="allow-anonymous"        <!-- Autoriser les commentaires anonymes -->
        reactions-enabled="true"        <!-- Activer les réactions emoji -->
        emit-metadata="false"           <!-- Envoyer les métadonnées -->
        input-position="bottom">        <!-- Position de la zone de saisie (top/bottom) -->
</script>
```

### Détails des principaux paramètres

*   **`issue-term` & `mappings`** : Si vous configurez `pathname`, l'issue est associée en fonction du chemin d'URL de la page actuelle. Cela garantit que les données de commentaires sont séparées sans confusion, même dans un environnement de blog multilingue (Multilingual Blog), car les chemins varient selon la langue.
*   **`theme`** : L'option `auto` détecte la requête média `prefers-color-scheme` du navigateur pour basculer automatiquement entre le mode sombre (Dark Mode) et le mode clair (Light Mode).
*   **`repo`** : Spécifie le repository cible où les commentaires seront stockés.

## Performance et résultats

Après avoir effectué le Build et le Deployment suite à la configuration, les avantages techniques suivants ont été confirmés :

1.  **Optimisation des ressources** : La dégradation des performances due au chargement de bibliothèques externes est minime, et les scores Lighthouse restent positifs.
2.  **Intégrité des données** : Grâce au mode de mapping basé sur l'URL, il a été confirmé qu'il n'y a pas d'interférence entre les données de commentaires des différents articles.
3.  **Expérience utilisateur (UX)** : Offre un environnement de feedback immédiat aux développeurs possédant un compte GitHub, sans procédure d'authentification supplémentaire.

## Conclusion

Basé sur GitHub Issues, utterances est la solution optimale pour implémenter des fonctionnalités de commentaires puissantes tout en conservant la légèreté d'un site statique. En particulier, l'efficacité opérationnelle est très élevée car aucun coût de gestion de base de données supplémentaire n'est requis et toutes les données sont gérées au sein de l'écosystème GitHub. Il est recommandé comme un outil d'interaction stable et léger pour les gestionnaires de blogs basés sur des SSG, y compris Hugo.