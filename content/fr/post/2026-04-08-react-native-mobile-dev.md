---
title: "Développer des applications mobiles avec React Native et Expo"
date: 2026-04-08T14:41:57+09:00
draft: false
tags:
  - ReactNative
  - Expo
  - Mobile
  - TypeScript
  - CrossPlatform
categories:
  - Mobile
---

Récemment, j'ai entrepris de porter mon projet d'AI VTuber, initialement conçu pour le web, vers une application mobile. Au début, je pensais simplement que "porter la version web sur mobile serait facile", mais une fois passé à l'environnement mobile, j'ai réalisé qu'il y avait bien plus de paramètres à prendre en compte que prévu. En particulier, en raison de la nature du personnage IA qui doit échanger de la voix en temps réel, la latence et les contraintes liées au mode arrière-plan (background), totalement différentes du web, ont été de véritables obstacles.

Dès le début du projet, ma première réflexion a porté sur le framework. Flutter était une option très séduisante, mais étant déjà familier avec l'écosystème React, j'ai jugé qu'il était plus efficace d'utiliser des technologies que je maîtrisais plutôt que de passer du temps à apprendre un nouveau langage comme Dart. Cependant, utiliser uniquement React Native CLI m'inquiétait à cause de la fatigue liée à la configuration des modules natifs et de l'environnement. Finalement, j'ai choisi Expo, et je pense que c'était une décision excellente. Expo permet de lever la complexité de React Native pur tout en fournissant les fonctionnalités natives nécessaires de manière très propre sous forme de SDK.

L'adoption de TypeScript durant le développement a été un coup de génie. Contrairement au web, si les transitions d'écran ou les paramètres de navigation d'une application mobile s'emmêlent, le débogage des erreurs d'exécution est beaucoup plus ardu. Grâce à TypeScript, j'ai pu gérer rigoureusement les props et les états échangés entre les composants, ce qui m'a permis de maintenir la sécurité des types (type safety) même à mesure que l'application grandissait.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// Avec TypeScript, on peut définir clairement le type des props.
interface WelcomeProps {
  name: string;
}

const WelcomeMessage = ({ name }: WelcomeProps) => {
  return (
    <View>
      <Text>Hello, {name}!</Text>
    </View>
  );
};

export default WelcomeMessage;
```

L'implémentation de la navigation a également été impressionnante. Auparavant, je galérais à structurer les stacks et à configurer React Navigation, mais depuis que j'utilise Expo Router, j'ai l'impression d'utiliser Next.js. Comme il s'agit d'un routage basé sur le système de fichiers, les routes sont générées automatiquement si la structure des dossiers est bien organisée, ce qui permet de maintenir un flux de développement fluide et naturel.

```tsx
import { Link } from 'expo-router';
import { View, Text } from 'react-native';

export default function Page() {
  return (
    <View>
      <Text>Ceci est la page d'index.</Text>
      <Link href="/details">Aller à la page de détails</Link>
    </View>
  );
}
```

Cependant, tout n'a pas été que plaisir technique. J'ai rencontré pas mal de difficultés sur la partie communication en temps réel et traitement audio, qui sont le cœur de l'application AI VTuber. Les connexions WebSocket, qui fonctionnaient parfaitement sur le web, se coupaient sur mobile dès que l'application passait en arrière-plan, ou devenaient instables à cause des politiques de gestion de l'énergie de l'OS. Il en allait de même pour le streaming audio. Contrairement à l' `AudioContext` du web, l'environnement mobile exige de gérer les sessions audio et de contrôler précisément les autorisations et la sortie audio selon que l'application est au premier plan (foreground) ou en arrière-plan. Durant ce processus, j'ai dû maximiser l'utilisation des API fournies par le SDK d'Expo tout en réfléchissant constamment à la manière de combiner des modules natifs pour combler les lacunes.

Le plus grand avantage d'Expo est qu'il trouve un excellent équilibre entre les modules natifs et le SDK. La plupart des fonctionnalités sont déjà incluses dans le SDK d'Expo, ce qui permet d'implémenter des fonctions de haut niveau sans toucher directement au code natif. Bien sûr, il arrive que l'on doive connecter soi-même des modules natifs pour certaines fonctions spécifiques, mais grâce à l'écosystème d'Expo, la barrière à l'entrée semble bien plus basse.

Enfin, l'aspect qui m'a le plus impressionné est le processus de build et de déploiement. Avant, je devais pousser les performances de mon MacBook au maximum pour builder une application iOS, ou m'épuiser à configurer l'environnement de build Android. Mais depuis que j'utilise EAS (Expo Application Services) Build, je peux effectuer les builds dans le cloud, sans être limité par les spécifications de mon ordinateur local. Une seule commande lance le build, et une fois terminé, l'application est prête pour le déploiement. Il est incroyable de voir à quel point un pipeline de déploiement peut être simplifié.

En fin de compte, ce projet m'a appris qu'un choix d'outils peut transformer radicalement l'expérience de développement. La combinaison de React Native et d'Expo ne se contente pas d'augmenter la productivité ; elle constitue une base puissante qui permet au développeur de se concentrer davantage sur la logique métier et l'expérience utilisateur. Si vous envisagez de développer une application mobile, Expo semble être un choix difficile à refuser.