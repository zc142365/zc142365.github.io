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

## Présentation

Cet article décrit les différences techniques rencontrées lors de la transition d'un projet AI VTuber, initialement implémenté dans un environnement web, vers une application mobile, ainsi que les stratégies de développement basées sur React Native et Expo pour résoudre ces défis. Contrairement à l'environnement web, le mobile présente des contraintes telles que la latence réseau (Latency), les restrictions d'exécution en arrière-plan (Background Execution Constraints) et les limitations de ressources dues aux politiques de gestion de l'énergie de l'OS. Nous détaillerons ici la stack technique choisie et les méthodes d'implémentation pour surmonter ces contraintes.

## Sélection de la stack technique et architecture

Le duo React Native et Expo a été choisi comme framework pour le développement de l'application mobile. Bien qu'il existe des alternatives comme Flutter, nous avons décidé de maximiser l'efficacité du développement en exploitant notre maîtrise de l'écosystème React existant.

Plutôt que d'utiliser le React Native CLI pur, nous avons adopté Expo afin de minimiser la complexité de la configuration des Native Modules. Expo fournit diverses fonctionnalités natives sous forme de SDK (Software Development Kit), créant un environnement où les développeurs peuvent utiliser des API de haut niveau sans avoir à écrire directement du code Java/Kotlin ou Objective-C/Swift.

De plus, nous avons introduit TypeScript pour prévenir les erreurs d'exécution (Runtime Error) liées à la montée en charge de l'application. Les applications mobiles étant sujettes à des crashs fréquents dus à des incohérences de types lors des transitions d'écran ou du passage de Navigation Parameters, l'assurance de la stabilité via une définition stricte des types est essentielle.

## Implémentation clé : Sécurité du typage et routage

### 1. Définition des interfaces de composants avec TypeScript
Pour éviter les erreurs lors du transfert de données entre les composants, nous utilisons des interfaces pour définir explicitement les types des Props.

```tsx
import React from 'react';
import { Text, View } from 'react-native';

// Définition stricte du type des Props passées au composant
interface WelcomeProps {
  name: string;
  age?: number; // Propriété optionnelle (Optional Property)
}

const WelcomeMessage = ({ name, age }: WelcomeProps) => {
  return (
    <View style={{ padding: 20 }}>
      <Text>User Name: {name}</Text>
      {age && <Text>User Age: {age}</Text>}
    </View>
  );
};

/**
 * Input Example:
 * <WelcomeMessage name="Alice" age={25} /> -> Fonctionne normalement
 * <WelcomeMessage name={123} /> -> Erreur de type lors de la compilation
 */
export default WelcomeMessage;
```

### 2. Routage basé sur le système de fichiers avec Expo Router
S'éloignant de la configuration traditionnelle de React Navigation, nous avons appliqué Expo Router, qui supporte le File-based Routing similaire à Next.js. Dans ce mode, la structure des répertoires devient directement la route de l'application, ce qui rend la gestion des chemins beaucoup plus intuitive.

```tsx
import { Link } from 'expo-router';
import { View, Text, StyleSheet } from 'react-native';

export default function IndexPage() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Page principale</Text>
      {/* Implémentation d'une navigation déclarative basée sur le chemin de fichier */}
      <Link href="/details" style={styles.link}>
        Aller à la page de détails
      </Link>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  title: { fontSize: 20, fontWeight: 'bold' },
  link: { marginTop: 10, color: 'blue' },
});

/**
 * Output:
 * Lorsque l'utilisateur clique sur le lien, il est immédiatement redirigé vers le composant situé au chemin app/details.tsx
 */
```

## Défis techniques : Communication en temps réel et traitement audio

L'implémentation de la fonction cœur du service AI VTuber, la communication vocale en temps réel, a révélé des difficultés techniques propres à l'environnement mobile.

### 1. Maintien de la connexion WebSocket et contraintes d'arrière-plan
Contrairement aux navigateurs web, les OS mobiles limitent souvent les connexions réseau ou suspendent les processus lorsque l'application passe en arrière-plan pour économiser la batterie. Cela a provoqué des déconnexions inattendues des connexions WebSocket. Pour y remédier, nous avons surveillé l'état de l'application (Foreground/Background) et optimisé la logique de reconnexion (Reconnection Logic) ainsi que les configurations de Background Tasks.

### 2. Gestion de l'Audio Session
L'API `AudioContext` du web diffère des politiques audio mobiles. Sur mobile, il est nécessaire de contrôler les sessions audio lors d'événements système (comme la réception d'un appel) ou de n'autoriser la sortie audio que lorsque l'application est au premier plan. En utilisant l'API de gestion audio fournie par le SDK Expo, nous avons pu contrôler précisément l'obtention des permissions audio (Permission) et le mode de lecture (Playback Mode) selon l'état de l'application.

## Processus de build et de déploiement : EAS (Expo Application Services)

Pour améliorer l'efficacité du build et du déploiement, nous avons adopté EAS (Expo Application Services). La méthode de build locale traditionnelle présentait l'inconvénient de consommer beaucoup de ressources matérielles et de nécessiter beaucoup de temps pour configurer les environnements de build Android et iOS séparément.

EAS Build fournit une infrastructure de build basée sur le cloud, offrant les avantages suivants :
- **Indépendance des ressources** : Le build est effectué sur des serveurs cloud, peu importe les spécifications de l'ordinateur local.
- **Cohérence de l'environnement** : Le build se déroulant dans un environnement cloud identique, cela évite le problème classique du "ça marche sur ma machine mais pas sur le serveur".
- **Automatisation du déploiement** : Facilité de mise en place d'un pipeline allant du build jusqu'au déploiement sur les stores.

```bash
# Exemple de commande de build cloud via EAS
# Exécution du build pour le simulateur iOS
eas build --profile development --platform ios

# Génération de l'Android App Bundle (AAB) et préparation au déploiement
eas build --profile production --platform android
```

## Conclusion

La combinaison de React Native et Expo permet d'abstraire efficacement les contraintes environnementales et la complexité inhérentes au développement d'applications mobiles. La sécurité du typage via TypeScript, la gestion efficace de la navigation avec Expo Router et le système de build cloud via EAS offrent un environnement où les développeurs peuvent se concentrer sur la logique métier et l'optimisation de l'expérience utilisateur (UX). En particulier, lors de l'implémentation de fonctionnalités nécessitant un contrôle de niveau natif comme la communication en temps réel, la maîtrise du SDK Expo devient un facteur clé de la productivité du développement.