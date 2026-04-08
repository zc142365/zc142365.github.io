---
title: "Implémentation de utterances : un système de commentaires basé sur GitHub Issues"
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

## Implémenter le système de commentaires utterances sur un blog Hugo

En gérant un blog avec Hugo, on finit par ressentir un certain manque à un moment donné. Après avoir écrit un article, on se demande souvent : « Est-ce que ce contenu est correct ? » ou « Qu'en pensent les autres ? ». Sans fonction de commentaires, le blog ressemble parfois à un simple journal intime où l'on parle tout seul. Pourtant, je ne voulais pas sacrifier la « légèreté », qui est l'un des grands avantages des Static Site Generators (SSG), en ajoutant une fonctionnalité trop lourde.

Mes réflexions se sont intensifiées en cherchant un système de commentaires. La première option qui m'est venue à l'esprit était Disqus. C'est très célèbre et riche en fonctionnalités, mais la présence de publicités sur le blog m'agaçait un peu, et surtout, j'avais l'impression que c'était trop lourd. Ensuite, j'ai examiné giscus. Il fonctionne sur la base de GitHub Discussions et constitue une alternative très intéressante. Cependant, je recherchais quelque chose de plus simple et d'encore plus intuitif.

Finalement, mon choix s'est porté sur utterances. Les raisons sont assez claires.

Premièrement, il fonctionne sur la base de GitHub Issues. L'idée d'utiliser les Issues de mon propre repository comme espace de stockage pour les commentaires, sans avoir à construire une base de données séparée, est très séduisante.
Deuxièmement, c'est open source et totalement gratuit.
Troisièmement, c'est extrêmement léger. Cela correspond parfaitement à la philosophie de mon blog : « aussi léger et rapide que possible ».

Le processus d'installation a été plus simple que prévu. Il faut d'abord installer l'application GitHub, et l'étape cruciale consiste à lui donner l'autorisation d'accéder à mon repository. Une fois l'application installée, il suffit de modifier le fichier de configuration de mon thème Hugo, `params.yml` (ou le fichier de configuration selon le thème).

Il y a quelques valeurs à surveiller attentivement lors de la configuration :

- `repo` : Vous devez indiquer votre nom d'utilisateur GitHub et le nom du repository. (ex: `username/repo-name`)
- `issue-term` : C'est le mot-clé utilisé pour identifier l'issue lors de la création d'un commentaire. On utilise généralement `-` ou un mot spécifique.
- `theme` : Définit le thème de la fenêtre de commentaires.

Une fonctionnalité qui m'a vraiment plu est le passage automatique au mode sombre. En réglant `theme: auto`, la fenêtre de commentaires s'adapte automatiquement au mode clair ou sombre de l'utilisateur ou du thème du site. Si j'avais dû implémenter cela moi-même, cela aurait été assez fastidieux, mais ici, une simple option règle tout.

De plus, comme je vise un blog multilingue, j'avais une inquiétude : si des articles en coréen et en anglais sont mélangés, les commentaires ne vont-ils pas s'entremêler ? En vérifiant, j'ai découvert qu'utterances distingue les issues en se basant sur le chemin de l'URL. Ainsi, les commentaires sont proprement séparés par langue ou par article. C'est un avantage énorme pour ceux qui gèrent un blog multilingue.

Enfin, compte tenu de la nature d'un blog de développeur, il faut être connecté pour laisser un commentaire. Le fait de pouvoir se connecter directement avec un compte GitHub est un vrai plus. Mes lecteurs étant majoritairement des développeurs, je pense que pouvoir communiquer via GitHub sans inscription supplémentaire est un avantage majeur.

Pour l'application réelle, voici l'exemple de code à configurer, tel qu'indiqué dans la documentation officielle :

```html
<script src="https://utteranc.es/client.js"
        repo="username/repo-name"
        issue-term="pathname"
        redirect-to="https://username.github.io"
        theme="auto"
        mappings="pathname"
        action="allow-anonymous"
        reactions-enabled="true"
        emit-metadata="false"
        input-position="bottom">
</script>
```

Après avoir terminé la configuration et reconstruit le blog, la fenêtre de commentaires est apparue de manière très propre. Je peux maintenant attendre les retours que l'on laissera sur mes articles. Choisir la légèreté d'utterances plutôt qu'un service lourd a été une excellente décision. Si vous gérez un blog avec Hugo et que vous hésitez sur le choix d'un système de commentaires, je vous recommande vivement d'utiliser utterances sans plus attendre.