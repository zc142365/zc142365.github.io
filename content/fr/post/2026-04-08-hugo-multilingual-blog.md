---
title: "Construire un blog multilingue en 8 langues avec Hugo"
date: 2026-04-08T14:38:27+09:00
draft: false
tags:
  - Hugo
  - i18n
  - Blog
  - Go
  - Multilingue
categories:
  - Web
---

## Aperçu

Suite à l'analyse du trafic mondial, une augmentation des utilisateurs provenant de divers pays a été constatée, rendant nécessaire la mise en place d'un environnement multilingue (Multilingual) dépassant le simple blog monolingue. Dans cet article, nous détaillons le processus technique de construction d'un blog multilingue prenant en charge un total de 8 langues, dont le coréen, l'anglais, le japonais, le chinois, le français, l'espagnol, le russe et l'arabe, en utilisant le générateur de sites statiques (Static Site Generator, SSG) Hugo.

## Conception de la structure du contenu multilingue

Il existe deux approches principales pour implémenter le multilingue dans Hugo. La première consiste à ajouter un code de langue (Language Code) en suffixe au nom du fichier, et la seconde consiste à séparer les répertoires de contenu (Content Directory) pour chaque langue. À mesure que le volume de contenu augmente, l'approche basée sur le nom de fichier entraîne une complexité de gestion exponentielle. C'est pourquoi ce projet adopte une structure où le `contentDir` est géré de manière indépendante pour chaque langue.

La configuration spécifique est effectuée dans la section `[languages]` du fichier `hugo.toml`, en spécifiant le `contentDir` et le poids (`weight`) pour chaque langue.

```toml
# hugo.toml 설정 예시
[languages]
  [languages.en]
    languageName = 'English'
    contentDir = 'content/en'
    weight = 1
  [languages.ko]
    languageName = '한국어'
    contentDir = 'content/ko'
    weight = 2
```

Grâce à cette configuration, en séparant physiquement les répertoires par langue tels que `content/en` et `content/ko`, nous avons minimisé les interférences lors de la modification ou de la gestion du contenu d'une langue spécifique et assuré la clarté de la structure des répertoires.

## Internationalisation de l'UI via i18n

Au-delà du corps du contenu, la gestion multilingue des éléments de l'interface utilisateur (User Interface, UI) tels que 'Read More' ou 'Search' est indispensable. Le codage en dur (hardcoding) réduirait l'efficacité de la maintenance, nous avons donc utilisé la fonctionnalité d'internationalisation (Internationalization, i18n) de Hugo. Cette méthode consiste à gérer les messages de l'UI en créant des fichiers `.toml` par langue dans le répertoire `i18n`.

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

Dans les fichiers templates, nous appelons la fonction Hugo comme suit pour rendre dynamiquement la chaîne de caractères correspondant à la langue actuellement active.

```html
<!-- templates/partials/read-more.html -->
<!-- 현재 언어 설정에 따라 자동으로 번역된 문자열 출력 -->
<a href="{{ .RelPermalink }}">{{ i18n "read_more" }}</a>

<!-- 출력 예시 (KO) -->
<a href="/posts/example/">더 읽기</a>

<!-- 출력 예시 (EN) -->
<a href="/posts/example/">Read More</a>
```

## Mise en place d'un pipeline de traduction automatique basé sur l'LLM

Traduire manuellement un volume massif de contenu couvrant 8 langues étant inefficace, nous avons mis en place un pipeline de traduction automatique utilisant un modèle de langage étendu (Large Language Model, LLM) exécuté localement. 

Le processus de fonctionnement du pipeline est le suivant :
1. Charger les fichiers Markdown existants via un script Python.
2. Envoyer le texte chargé à l'API du LLM local. À cette étape, un prompt soigneusement conçu est transmis pour éviter toute distorsion des termes techniques du blog.
3. Recevoir les résultats traduits et les enregistrer sous forme de nouveaux fichiers Markdown dans le `contentDir` spécifié pour chaque langue.

Ce processus a permis de réduire le temps de création de contenu tout en maintenant la cohérence des termes techniques grâce au prompt engineering.

## Support de la mise en page RTL (Right-to-Left)

Certaines langues, comme l'arabe (ar), utilisent un format RTL (Right-to-Left) où le texte s'écrit de droite à gauche. Cela signifie qu'au-delà de la simple traduction du texte, l'ensemble de la mise en page (layout) de la page web doit être inversé. 

Pour résoudre ce problème, nous avons implémenté une logique qui insère dynamiquement l'attribut `dir` dans la balise HTML `<html>` pour indiquer la direction de la langue actuelle.

```html
<!-- layouts/_default/baseof.html -->
<!DOCTYPE html>
<html lang="{{ .Language.Lang }}" dir="{{ if eq .Language.Lang "ar" }}rtl{{ else }}ltr{{ end }}">
<head>
    ...
</head>
<body>
    ...
</body>
</html>
```

Au niveau du CSS, nous utilisons la propriété `direction: rtl;` pour contrôler l'alignement et le flux de la mise en page, afin d'offrir une expérience utilisateur (User Experience, UX) fluide et naturelle aux utilisateurs arabophones.

## Déploiement et intégration de services externes

Lors du processus de déploiement via GitHub Pages, des problèmes de chemin ont surgi en raison de la configuration des codes de langue (Language Code). En particulier, lors de la configuration du chinois (`zh`), certains environnements exigent des codes détaillés tels que `zh-cn`. Nous avons donc analysé les exigences de chaque environnement de déploiement pour aligner les codes de langue. Nous avons confirmé que le code de langue n'est pas qu'un simple nom, mais un identifiant clé qui détermine le chemin (Path) du système.

De plus, pour faciliter la communication entre les utilisateurs mondiaux, nous avons adopté `utterances`, un système de commentaires basé sur GitHub Issues. `utterances` génère des sections de commentaires indépendantes en fonction du chemin (Path) de chaque langue, ce qui permet de collecter systématiquement les retours des utilisateurs, même dans un environnement multilingue.

## Conclusion

Grâce à la séparation des `contentDir` de Hugo, à la fonctionnalité `i18n` et au contrôle de la mise en page via le support RTL, nous avons réussi à construire un blog multilingue prenant en charge 8 langues. Nous avons constaté que, au-delà des configurations techniques, les détails de la mise en page tenant compte des spécificités de chaque langue sont des éléments essentiels pour offrir un service multilingue de haute qualité.