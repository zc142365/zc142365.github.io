---
title: "Implémenter le routage automatique basé sur la langue du navigateur sur GitHub Pages"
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

## Aperçu

Pour optimiser l'expérience utilisateur (User Experience, UX) lors de la gestion d'un site multilingue (Multilingual Site), une fonctionnalité de redirection automatique vers le chemin correspondant aux paramètres linguistiques du visiteur est essentielle. Cet article décrit une méthode technique pour implémenter un routage automatique côté client (Client-side) en utilisant JavaScript et les API du navigateur dans un environnement d'hébergement statique (Static Hosting) tel que GitHub Pages, où la logique côté serveur ne peut pas être modifiée.

## Contraintes des environnements d'hébergement statique

Dans un environnement de serveur web classique (Nginx, Node.js, etc.), il est possible d'effectuer une redirection immédiate côté serveur en analysant la valeur `Accept-Language` de l'en-tête de la requête HTTP (Request Header). Cependant, GitHub Pages est un service d'hébergement utilisant la génération de sites statiques (Static Site Generation, SSG), ce qui signifie qu'il ne permet pas de contrôler les opérations côté serveur.

Par conséquent, au lieu d'une redirection côté serveur, il faut adopter une approche de routage côté client où le script chargé dans le navigateur détecte l'environnement client et modifie le chemin.

## Mécanisme de mise en œuvre clé

Pour résoudre les problèmes de redirection infinie (Infinite Redirection) et de non-respect de l'intention de l'utilisateur lors de l'implémentation du routage automatique, nous utilisons les trois stratégies suivantes.

### 1. Détection de la langue du navigateur
Nous utilisons l'API `navigator.language` pour identifier la langue configurée dans le navigateur de l'utilisateur. Comme cette valeur contient un code de langue conforme à la norme ISO 639-1, nous la parseons pour la comparer à notre liste de langues supportées.

### 2. Gestion de l'état de session
Pour éviter qu'une redirection automatique ne se déclenche à nouveau si l'utilisateur change manuellement la langue, nous utilisons `sessionStorage`. Une fois la redirection effectuée avec succès, un flag spécifique est enregistré dans le stockage de session, empêchant le script de s'exécuter à nouveau tant que la session est active.

### 3. Optimisation du périmètre d'exécution
L'exécution du script sur toutes les pages entraînerait des calculs inutiles. Nous utilisons donc la variable `.IsHome` du moteur de template Hugo pour limiter l'exécution du script uniquement lors de l'accès au chemin racine (`/`).

## Implémentation détaillée

La liste des langues supportées comprend 8 codes : `ko`, `en`, `ja`, `zh-cn`, `fr`, `es`, `ru`, `ar`. Voici le code JavaScript pour l'implémenter.

```html
{{ if .IsHome }}
<script>
  (function() {
    // 1. 세션 스토리지 내 리디렉션 수행 여부 확인
    const redirected = sessionStorage.getItem('languageRedirected');
    if (redirected) return;

    // 2. 지원 가능한 언어 코드 목록 (ISO 639-1 기반)
    const supportedLanguages = ['ko', 'en', 'ja', 'zh-cn', 'fr', 'es', 'ru', 'ar'];
    
    // 3. navigator.language를 통한 브라우저 언어 정보 추출
    // 예: 'ko-KR' 또는 'en-US' -> 'ko' 또는 'en' 추출
    const userLang = navigator.language || navigator.userLanguage;
    const shortLang = userLang.split('-')[0];

    // 4. 지원 언어 포함 여부 검증 및 리디렉션 수행
    if (supportedLanguages.includes(shortLang)) {
      // 해당 언어 경로로 이동 (예: /ja/)
      window.location.pathname = '/' + shortLang + '/';
      
      // 5. 현재 세션 동안 리디렉션 재실행 방지를 위한 플래그 저장
      sessionStorage.setItem('languageRedirected', 'true');
    }
  })();
</script>
{{ end }}
```

**Exemple d'entrée/sortie (I/O Example) :**

| Type | Valeur de donnée | Remarques |
| :--- | :--- | :--- |
| **Input (navigator.language)** | `"ja-JP"` | Langue configurée du navigateur |
| **Input (sessionStorage)** | `null` | Aucun historique de redirection |
| **Action** | `window.location.pathname = '/ja/'` | Exécution du changement de chemin |
| **Output (sessionStorage)** | `"languageRedirected": "true"` | Enregistrement de l'état terminé |

## Performance et considérations

### Aspect performance
Comme ce script ne s'exécute qu'une seule fois sur la page racine, son impact sur la performance de chargement de la page (Page Load Performance) est minime. En particulier, l'utilisation des templates conditionnels de Hugo permet d'éviter la création inutile d'éléments DOM (Document Object Model).

### Aspect UX
La redirection automatique est un outil d'assistance pour le confort de l'utilisateur. Pour pallier l'utilisation d'un VPN ou le cas où la langue configurée dans le navigateur ne correspond pas à la langue réellement préférée, il est impératif de placer un menu de sélection de langue (Language Switcher) explicite dans l'en-tête (Header) ou la barre latérale (Sidebar) du site. L'essentiel est de concevoir le système de manière à ce que la redirection automatique ne porte pas atteinte au libre choix de l'utilisateur.