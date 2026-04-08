---
title: "Créer des applications de bureau multiplateformes avec Electron"
date: 2026-04-08T14:40:36+09:00
draft: false
tags:
  - Electron
  - TypeScript
  - React
  - Desktop
  - Vite
categories:
  - Desktop
---

Ces derniers temps, créer des applications de bureau avec des technologies web est devenu une véritable tendance, alors j'ai décidé de mener quelques projets en combinant Electron, Vite et React. Auparavant, mettre en place un environnement Electron demandait énormément d'efforts, de la configuration de Webpack à la séparation des processus, mais en utilisant `electron-vite`, la mise en place de l'environnement de développement est devenue incroyablement rapide. Le fait de pouvoir profiter du puissant HMR (Hot Module Replacement) de Vite directement dans Electron est un avantage majeur. Au lieu de perdre du temps sur la configuration, j'ai pu me concentrer immédiatement sur l'écriture du code.

Pour l'UI, j'ai utilisé React et TypeScript, car la sécurité du typage est cruciale pour créer l'interface sophistiquée propre aux applications de bureau. Il est particulièrement difficile de déboguer lorsque les types ne correspondent pas lors de l'échange de données entre le main process et le renderer process. Côté design, j'ai choisi Chakra UI, et cela s'est avéré plus utile que prévu pour le développement d'une application de bureau. Il est facile de gérer des mises en page réactives même lorsque la taille de la fenêtre change, et la prise en charge du mode sombre selon le thème du système est très propre.

L'un des projets les plus intéressants a été d'encapsuler `bolt.diy`, un IDE de codage IA basé sur le navigateur, dans Electron pour en faire une application de bureau. Plutôt que d'occuper un simple onglet dans un navigateur, le fait de s'exécuter sous forme d'application indépendante lui donne vraiment une dimension d'« outil ». Un autre projet consistait à builder `Open-LLM-VTuber` en tant qu'application de bureau. Je voulais créer un environnement où un VTuber IA reste affiché dans un coin de l'écran pendant le travail ; l'utilisation d'Electron m'a permis de conserver les technologies web tout en garantissant l'indépendance d'une application de bureau, ce qui est très satisfaisant.

Le point crucial lors de la création d'une application Electron est de comprendre la structure entre le main process et le renderer process, et de savoir comment utiliser l'IPC (Inter-Process Communication). Le main process possède les privilèges système, tandis que le renderer process gère l'UI que nous voyons. Pour des raisons de sécurité, la communication entre les deux passe par `preload.js`, et l'utilisation de `contextBridge`, comme recommandé par la documentation officielle d'Electron, est la méthode la plus sûre.

En pratique, pour implémenter une structure où le main process traite une requête spécifique et renvoie le résultat au renderer, je me suis appuyé sur le code de référence de la documentation officielle d'Electron.

```javascript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
const version = await window.electronAPI.getVersion()
console.log(version)
```

En utilisant `ipcMain.handle` et `ipcRenderer.invoke` de cette manière, l'échange de données de façon asynchrone s'est fait de manière très fluide.

Le défi le plus important durant le projet a été d'implémenter la possibilité de changer librement entre plus de 19 différents fournisseurs de LLM au sein de l'application. L'utilisateur devait pouvoir choisir et utiliser différentes API comme OpenAI, Anthropic ou Google Gemini. Comme les spécifications d'API diffèrent pour chaque fournisseur, la clé a été de définir une interface commune et de concevoir une structure basée sur l'héritage. En créant cette couche d'abstraction, il est devenu facile d'ajouter de nouveaux fournisseurs sans toucher à l'UI ou à la logique existante.

Enfin, une fois le développement terminé, vient l'étape de la configuration du build multiplateforme pour Windows, macOS et Linux. Vérifier que les fichiers exécutables sont correctement générés pour chaque OS avec `electron-builder` a demandé une attention particulière, mais heureusement, l'environnement `electron-vite` dispose d'un pipeline de build bien organisé, ce qui m'a permis de créer les fichiers de déploiement sans trop de difficultés. Bien que l'emplacement de la barre de menus ou la gestion des fenêtres varie légèrement selon l'OS, j'ai réalisé que créer une application multiplateforme est bien plus simple que prévu si la configuration de base du build est bien faite.

En conclusion, la combinaison Electron + Vite + React est un stack extrêmement attrayant qui permet de concilier productivité, performance et extensibilité. Si vous envisagez de développer une application de bureau, je vous recommande vivement d'essayer cette combinaison.