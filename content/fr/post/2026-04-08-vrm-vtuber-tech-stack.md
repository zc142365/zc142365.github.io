---
title: "VRM et la stack technique VTuber : implémenter un avatar 3D sur le Web"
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

# Construire une stack technique pour avatars VRM et VTuber basés sur le Web

La technologie VTuber est en pleine effervescence ces derniers temps. Au-delà de la simple utilisation de logiciels de streaming, j'ai eu envie de construire moi-même un système capable de rendre un avatar et d'interagir avec lui en combinant des technologies Web et de l'IA. J'ai donc progressivement assemblé une stack technique pour faire tourner des modèles VRM sur le Web et les animer comme de véritables personnages vivants grâce à l'IA.

La première étape a été de comprendre le format VRM. Créé par Pixiv, le format VRM est un standard pour les avatars 3D, et je pense que c'est un coup de génie. Auparavant, l'utilisation de modèles 3D dépendait souvent de logiciels spécifiques, mais grâce au VRM, un standard commun est apparu, utilisable sur le Web et diverses plateformes. Cela m'a permis de passer librement d'un viewer Web à une application de bureau avec un seul et même modèle.

Pour implémenter la 3D sur le Web, mon premier réflexe a été Three.js. C'est la référence absolue de la 3D Web, avec une documentation abondante et un écosystème de bibliothèques très solide. Cependant, charger simplement un modèle VRM ne suffisait pas. La bibliothèque `@pixiv/three-vrm` était indispensable pour gérer correctement les expressions faciales et la structure des bones (os) propres au format VRM. En suivant les recommandations de la documentation officielle, j'ai chargé le modèle en enregistrant le `VRMLoaderPlugin` dans le `GLTFLoader`.

```javascript
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin } from '@pixiv/three-vrm/lib/loaders/GLTFLoaderVRMPlugin.js';

const loader = new GLTFLoader();

// On enregistre le VRMLoaderPlugin pour permettre l'interprétation des données VRM
loader.register((parser) => {
  return new VRMLoaderPlugin(parser);
});

loader.load(
  'path/to/model.vrm',
  (gltf) => {
    const vrm = gltf.userData.vrm;
    // Une fois le modèle chargé, on l'ajoute à la scène
    scene.add(vrm.scene);
    console.log('VRM model loaded:', vrm);
  },
  (progress) => console.log('Loading progress:', progress),
  (error) => console.error('An error happened:', error)
);
```

Une fois que j'ai réussi à afficher le modèle avec Three.js, j'ai voulu tester l'implémentation d'un viewer avec Babylon.js. Il était intéressant de comparer les deux, car les méthodes de rendu et de calcul physique diffèrent selon le moteur. Babylon.js donne une impression plus proche d'un moteur de jeu, ce qui est un avantage certain lors de la configuration de scènes complexes.

Un modèle qui reste immobile manque forcément de vie. J'ai donc consacré beaucoup d'efforts à l'implémentation des animations. Au lieu de simplement jouer des mouvements, j'ai utilisé le format VRMA (VRM Animation). L'avantage majeur du VRMA est qu'il stocke les données d'animation séparément, permettant de les gérer indépendamment du fichier du modèle. Pour que le personnage puisse saluer, sourire ou danser de manière fluide selon la situation, j'ai préparé une dizaine d'animations prédéfinies ; c'est l'étape qui a demandé le plus de travail sur l'ensemble du projet.

La touche finale du projet a été l'intégration d'Open-LLM-VTuber. L'objectif était de dépasser le simple avatar visuel pour créer un "personnage virtuel" capable de dialoguer avec l'utilisateur. J'ai utilisé un LLM (Large Language Model) pour créer le "cerveau" du personnage, et le TTS (Text-to-Speech) pour lui donner une "voix". En y ajoutant la synchronisation labiale (Lip-sync) des données VRM, j'ai fait en sorte que la bouche de l'avatar bouge en temps réel au rythme de la parole de l'IA. L'expérience de voir le cerveau, la voix et le corps connectés en un seul être a été véritablement exaltante.

Bien que tout ait été implémenté avec des technologies Web, la réflexion sur l'expérience utilisateur m'a conduit à conclure qu'une application indépendante serait préférable à un simple onglet de navigateur. J'ai donc utilisé Electron pour packager le tout sous forme d'application de bureau. Cela permet de conserver toute la stack technique Web tout en offrant à l'utilisateur une expérience d'installation et d'exécution similaire à celle d'un logiciel de streaming classique.

Enfin, j'ai effectué une comparaison pour ceux qui hésiteraient entre Live2D et VRM. Live2D excelle par son esthétique 2D unique et la précision de ses expressions faciales, ce qui en fait le meilleur choix pour un style animation. En revanche, comme VRM est un modèle 3D, il offre l'avantage écrasant d'une liberté totale de mouvement de caméra et d'une mise en scène spatiale. Pour l'optimisation des ressources et l'évolutivité dans un environnement Web, j'ai trouvé que VRM était bien plus avantageux.

En conclusion, ce projet m'a permis de confirmer qu'il est tout à fait possible de construire un système VTuber puissant et immersif en utilisant uniquement des technologies Web. Je souhaite désormais faire évoluer cette stack pour créer des avatars encore plus intelligents.