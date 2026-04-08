---
title: "Stack technologique VRM et VTuber : implémenter des avatars 3D sur le Web"
date: 2026-04-08T14:39:58+09:00
draft: false
tags:
  - VRM
  - VTuber
  - Three.js
  - Babylon.js
  - WebGL
categories:
  - Web
  - 3D
---

## Aperçu

Récemment, la technologie VTuber a dépassé le simple usage de logiciels de streaming pour s'étendre vers des systèmes interactifs combinant le rendu en temps réel basé sur les technologies Web et l'intelligence artificielle (AI). Cet article analyse la stack technologique permettant de construire des personnages virtuels intelligents en implémentant des avatars 3D dans un environnement de navigateur Web basés sur le format VRM, tout en intégrant des Large Language Models (LLM) et des technologies de synthèse vocale (TTS).

## Comprendre le format standard VRM

La clé de l'implémentation d'avatars 3D réside dans l'utilisation du format VRM (Virtual Reality Model). VRM est un format standard pour les avatars 3D établi par Pixiv, offrant une interopérabilité qui ne dépend pas d'un logiciel spécifique. Il résout le problème de la fragmentation des données de modèles 3D par plateforme et permet d'utiliser les mêmes données de modèle de manière cohérente dans divers environnements tels que les visionneuses Web, les applications de bureau et les plateformes de métavers.

## Architecture de rendu 3D basée sur le Web

### Three.js et @pixiv/three-vrm
Pour implémenter des graphismes 3D dans un environnement Web, nous utilisons la bibliothèque Three.js basée sur WebGL (Web Graphics Library). Cependant, un chargeur GLTF (GL Transmission Format) classique ne suffit pas pour contrôler la structure de données spécifique des modèles VRM. Pour contrôler la structure des bones du modèle VRM, accéder aux données d'expressions (Expression) et effectuer des déformations de mesh, la bibliothèque `@pixiv/three-vrm` est indispensable.

Lors du chargement du modèle, il est nécessaire de configurer un parser capable d'interpréter les données VRM en enregistrant un `VRMLoaderPlugin` dans le `GLTFLoader`.

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// Enregistrement du VRMLoaderPlugin pour définir le processus d'interprétation des données VRM
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    // Accès à l'objet VRM chargé via gltf.userData
    const vrm = gltf.userData.vrm;
    
    // Ajout du modèle à la scène (Scene)
    scene.add(vrm.scene);
    
    /**
     * Exemple d'E/S
     * Input: 'path/to/model.vrm' (chemin du fichier VRM)
     * Output: vrm object (objet permettant de contrôler Expression, Bone, BlendShape)
     */
    console.log('VRM model loaded:', vrm);
  },
  (progress) => {
    console.log(`Loading progress: ${progress.loaded / progress.total * 100}%`);
  },
  (error) => {
    console.error('An error occurred during loading:', error);
  }
);
```

### Comparaison des moteurs avec Babylon.js
En plus de Three.js, une implémentation via Babylon.js est possible. Babylon.js possède une nature plus proche d'un moteur de jeu (Game Engine) que Three.js, offrant des fonctionnalités optimisées pour les calculs physiques (Physics Engine) et la configuration de scènes complexes. Il est crucial de choisir le moteur adapté aux spécifications de votre projet en tenant compte des différences entre leurs pipelines de rendu et leurs méthodes de gestion des ressources.

## Implémentation de l'animation et de l'interaction

### Gestion de l'animation avec VRMA
Pour l'implémentation des mouvements du personnage, nous appliquons le format VRMA (VRM Animation). VRMA est une norme qui sépare les données d'animation du fichier du modèle, offrant la flexibilité de remplacer uniquement les données d'animation sans modifier le modèle. Dans ce système, nous avons construit 11 types d'animations prédéfinies (salutation, rire, danse, etc.) pour réaliser des transitions (Transition) de mouvements naturelles selon la situation.

### Intégration de l'IA : Architecture Open-LLM-VTuber
Pour implémenter un personnage intelligent dépassant le simple rendu, nous combinons la stack technologique suivante :

1.  **Le Cerveau (Brain) :** Utilise un LLM (Large Language Model) pour interpréter les questions de l'utilisateur et générer des réponses conformes à la personnalité du personnage.
2.  **La Voix (Voice) :** Convertit le texte généré en données vocales via un moteur TTS (Text-to-Speech).
3.  **Le Corps (Body) :** Synchronise en temps réel les données de sortie audio du TTS avec les données de mouvement des lèvres (Lip-sync) du VRM, afin que la bouche de l'avatar bouge en accord avec la sortie vocale.

## Déploiement et optimisation

Bien qu'il s'agisse d'un système basé sur des technologies Web, nous utilisons Electron pour le packager en tant qu'application de bureau afin d'assurer le confort de l'utilisateur et un environnement d'exécution indépendant. Cela permet de surmonter les contraintes du navigateur et d'offrir une expérience utilisateur (UX) similaire aux logiciels de streaming classiques.

### Comparaison technique : Live2D vs VRM
| Critère de comparaison | Live2D | VRM (3D) |
| :--- | :--- | :--- |
| **Dimension** | 2D (accent sur l'esthétique plane) | 3D (accent sur la sensation d'espace) |
| **Mouvement de caméra** | Limité (déplacement sur l'axe Z impossible) | Libre (rendu multi-angle possible) |
| **Extensibilité** | Nécessite des dessins 2D sophistiqués | Réutilisation d'assets 3D et effets physiques faciles |
| **Optimisation Web** | Avantageux pour la légèreté des ressources | Nécessite un rendu haute performance via WebGL |

## Conclusion

En combinant une stack technologique Web (Three.js, VRM, LLM, Electron), il est possible de construire un système de personnages virtuels hautement immersif, même dans un environnement de navigateur. Le format VRM augmente l'efficacité du développement grâce à la standardisation des modèles 3D, tandis que la combinaison avec les technologies d'IA fait évoluer l'avatar d'un simple objet visuel vers un agent d'interaction actif.