---
title: "Construire un blog multilingue en 8 langues avec Hugo"
date: 2026-04-08T14:38:27+09:00
draft: false
tags:
  - Hugo
  - i18n
  - Blog
  - Go
  - Multilingual
categories:
  - Web
---

En analysant le trafic récent de mon blog, j'ai remarqué que des utilisateurs étrangers arrivaient de sources inattendues. J'ai réalisé que je ne devais pas me contenter de publier des articles uniquement en coréen, mais que je devais créer une structure permettant de communiquer avec le monde entier. C'est pourquoi j'ai décidé de me lancer dans un grand projet : construire un blog multilingue supportant pas moins de 8 langues avec Hugo. C'était un projet colossal incluant le coréen, l'anglais, le japonais, le chinois, le français, l'espagnol, le russe et même l'arabe.

Lors de la configuration initiale de Hugo, ma principale préoccupation était la méthode de mise en œuvre du multilingue. Hugo propose deux approches : ajouter un code de langue après le nom du fichier, ou séparer le `contentDir` par langue. Comme le volume d'articles allait augmenter, j'ai craint que la méthode par nom de fichier ne devienne ingérable. J'ai donc choisi l'approche `contentDir`, qui consiste à diviser les répertoires par langue. Cela permet de séparer complètement les dossiers de contenu pour chaque langue, ce qui rend la structure beaucoup plus propre.

La configuration réelle s'est faite dans le fichier `hugo.toml`, en spécifiant le `contentDir` pour chaque langue, comme indiqué dans la documentation officielle de Hugo.

```toml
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

Grâce à cette configuration, je peux gérer mes dossiers par langue, comme `content/en` ou `content/ko`. La structure étant claire, il est facile de modifier ou de gérer les articles d'une langue spécifique sans confusion.

Cependant, traduire les articles ne suffisait pas. Il fallait également traduire toutes les chaînes de caractères de l'interface utilisateur (UI), telles que "Read More" ou "Search". Pour éviter que la maintenance ne devienne un enfer en les codant en dur, j'ai utilisé la fonctionnalité `i18n` de Hugo. Cette méthode consiste à créer des fichiers `.toml` par langue dans un dossier `i18n` pour gérer les messages de l'UI.

```toml
# i18n/en.toml
[read_more]
other = "Read More"

# i18n/ko.toml
[read_more]
other = "더 읽기"
```

De cette façon, on peut appeler ces chaînes dans les templates via `{{ i18n "read_more" }}`, et Hugo chargera automatiquement la chaîne correspondant à la langue actuelle. Pour la traduction de l'UI, cette méthode semble être la solution idéale.

Le plus grand défi a sans doute été le travail de traduction lui-même. Il était presque impossible de traduire manuellement des articles dans 8 langues. J'ai donc mis en place un pipeline de traduction automatique en utilisant un LLM tournant localement. J'ai écrit un script Python qui lit les fichiers Markdown existants, les envoie à l'API du LLM local, puis enregistre le résultat traduit dans le dossier de la langue correspondante. Au début, la qualité de la traduction était irrégulière, mais en affinant les prompts, j'ai réussi à maintenir la terminologie spécifique propre aux blogs techniques. Grâce à ce pipeline, le temps nécessaire pour remplir le contenu des 8 langues a été considérablement réduit.

Parmi les langues, l'arabe (ar) a été particulièrement complexe. L'arabe étant une langue RTL (Right-to-Left), le texte s'écrit de droite à gauche, ce qui signifie que la traduction seule ne suffit pas : toute la mise en page doit être inversée. Il a fallu utiliser correctement la propriété `direction: rtl;` en CSS et, surtout, gérer dynamiquement l'attribut `dir` sur la balise `html` selon la langue. J'ai eu un moment de découragement en voyant la mise en page se briser lors du premier affichage d'une page en arabe, mais j'ai pu résoudre le problème proprement en contrôlant les attributs HTML.

L'étape du déploiement a également réservé des surprises. En déployant sur GitHub Pages, j'ai rencontré des difficultés avec les codes de langue, particulièrement pour le chinois. Je voulais utiliser `zh`, mais certains environnements exigeaient `zh-cn`, ce qui créait des problèmes de chemins d'accès. Finalement, j'ai dû comparer la documentation officielle avec les exigences de l'environnement de déploiement pour ajuster chaque code de langue un par un. Ce processus m'a fait réaliser que le code de langue n'est pas qu'un simple nom, mais une clé cruciale qui détermine les chemins de tout le système.

Enfin, l'élément le plus important d'un blog multilingue est la communication. Sans fonction de commentaire, un blog devient un simple panneau d'affichage unidirectionnel. J'ai choisi d'utiliser `utterances` pour construire mon système de commentaires. `utterances` fonctionne sur la base des GitHub Issues, et j'ai pu confirmer que la section des commentaires se génère correctement selon le chemin de chaque langue, même dans un environnement multilingue. Grâce à cela, les utilisateurs du monde entier peuvent laisser leurs avis librement dans leur propre langue.

En construisant ce blog en 8 langues, j'ai appris que le flux du contenu et les détails de la mise en page sont tout aussi importants que la configuration technique. Plus qu'une simple multiplication des langues, le processus consistant à veiller à ce que les utilisateurs de chaque zone linguistique ne ressentent aucune étrangeté a été très enrichissant. Mon blog est désormais prêt à être lu partout dans le monde.