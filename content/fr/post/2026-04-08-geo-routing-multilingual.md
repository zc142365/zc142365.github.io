---
title: "Implémenter un routage automatique basé sur la langue du navigateur avec GitHub Pages"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - JavaScript
  - i18n
  - GitHub Pages
  - Geo-routing
  - Hugo
categories:
  - Web
---

## Implémenter une redirection automatique basée sur la langue du navigateur pour un site multilingue sur GitHub Pages

Lorsque l'on gère un blog multilingue, une question revient sans cesse : "Comment puis-je afficher immédiatement le contenu dans la langue la plus confortable pour l'utilisateur dès qu'il arrive sur le site ?"

Mon site est un site statique construit avec Hugo et hébergé sur GitHub Pages. Si un utilisateur japonais accède à la racine de mon site (`example.com/`) et tombe soudainement sur une page en coréen, l'expérience utilisateur (UX) en pâtira, peu importe la qualité du contenu. Comme on ne peut pas forcer chaque utilisateur à chercher un menu de sélection de langue, j'ai décidé d'implémenter une fonctionnalité qui lit les paramètres du navigateur pour rediriger automatiquement l'utilisateur vers le bon chemin linguistique (par exemple `/ja/`).

### Un environnement où la redirection côté serveur est impossible

Habituellement, ce type de fonctionnalité est traité de manière standard en lisant l'en-tête `Accept-Language` via une configuration Nginx ou un environnement serveur comme Node.js. Cependant, GitHub Pages est, par définition, un service d'hébergement "statique". Cela signifie que nous ne pouvons pas manipuler la logique serveur à notre guise.

Finalement, la seule option qui s'offrait à moi était de **traiter cela côté client (navigateur) avec JavaScript**. Il s'agit de faire faire au navigateur ce que le serveur aurait normalement fait.

### La stratégie clé : `navigator.language` et `sessionStorage`

Comme on peut le voir dans la documentation MDN, il est très facile de savoir quelle est la langue par défaut du navigateur grâce à l'API `navigator.language`. Il suffit de lire cette valeur et de la comparer à la liste des langues que je prends en charge.

Cependant, il y a un point de vigilance important. Si l'on se contente de détecter la langue pour rediriger, on risque de tomber dans le piège de la "redirection infinie" ou de la "redirection forcée" lorsqu'un utilisateur change manuellement de langue. Par exemple, si un utilisateur coréen souhaite lire du contenu en anglais et se rend sur la page anglaise, mais que le site le renvoie systématiquement vers le coréen à chaque chargement de page, cela deviendra vite agaçant.

C'est pourquoi j'ai choisi d'utiliser `sessionStorage`. L'idée est de laisser une trace indiquant que "la redirection basée sur la langue a déjà été effectuée durant cette session". Ainsi, la redirection automatique ne s'exécutera qu'une seule fois, tant que l'utilisateur ne ferme pas son onglet de navigateur.

### Processus d'implémentation

Je prends en charge un total de 8 langues : `ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, `ar`. J'ai créé une table de correspondance pour ces langues et conçu la logique pour qu'elle ne s'active que si le code de langue du navigateur correspond à l'un d'entre eux.

De plus, ce script n'a pas besoin de tourner sur l'ensemble du site. Il doit s'exécuter uniquement lors de l'accès à la page racine (la page d'accueil). Comme j'utilise des templates Hugo, je peux gérer cela très proprement en utilisant la variable intégrée `.IsHome`. De cette façon, le script ne s'exécute pas inutilement lorsque l'utilisateur navigue sur d'autres pages linguistiques (par exemple `/en/about/`), ce qui est bénéfique pour les performances.

Voici le code réellement appliqué :

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. Vérifier dans le sessionStorage si une redirection a déjà été effectuée
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. Mapping des langues supportées
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. Détection de la langue du navigateur (MDN: navigator.language)
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0]; // 'ko-KR' -> 'ko'

    // 4. Vérifier si la langue est supportée, puis rediriger
    if (supportedLanguages.includes(shortLang)) {
      // Redirection vers le chemin linguistique (ex: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. Enregistrer pour ne pas rediriger à nouveau durant cette session
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

### Réflexions après application

Après avoir testé l'implémentation, les résultats sont très satisfaisants. En accédant au site avec un navigateur configuré en anglais, j'ai pu constater la redirection immédiate vers `/en/`. Surtout, grâce à `sessionStorage`, le fait de revenir à l'accueil depuis une page en anglais n'entraîne pas de redirection inutile et répétitive.

Bien sûr, ce n'est pas parfait. Pour les utilisateurs utilisant un VPN ou dont la langue préférée diffère de la configuration du navigateur, cela peut rester inconfortable. C'est pourquoi je pense qu'il est impératif de placer un **"Language Switcher" (menu de sélection manuelle de la langue)** de manière claire dans la barre latérale ou l'en-tête. La redirection automatique doit être une "aide", et non une "contrainte".

Malgré les contraintes liées au site statique, ce fut une expérience enrichissante qui m'a permis de réfléchir en profondeur à l'utilisation des API du navigateur et du stockage de session. J'espère que cet article sera utile aux autres développenieurs qui souhaitent gérer un site multilingue avec GitHub Pages.