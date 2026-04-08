---
title: "Créer une application de bureau multiplateforme avec Electron"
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

## Présentation

Avec la démocratisation du développement d'applications de bureau (Desktop Application) utilisant les technologies web, l'efficacité d'une stack de développement combinant Electron, Vite, React et TypeScript est de plus en plus mise en avant. Auparavant, la complexité liée à la configuration de Webpack et à la séparation des processus lors de la mise en place d'un environnement Electron était un frein à la productivité. Cependant, l'adoption de `electron-vite` permet désormais de bénéficier des fonctionnalités HMR (Hot Module Replacement) de Vite au sein de l'environnement Electron, réduisant ainsi le temps de configuration et permettant de se concentrer davantage sur l'écriture du code.

## Architecture et environnement de développement

Electron fonctionne sur la base d'une architecture multi-processus (Multi-process Architecture). Elle se divise clairement entre le processus principal (Main Process), qui contrôle les privilèges système et accède aux API au niveau de l'OS, et le processus de rendu (Renderer Process), qui assure le rendu de l'interface utilisateur (UI).

Pour ce projet, l'architecture a été construite avec la stack technologique suivante :

* **Frontend Framework** : React
* **Language** : TypeScript (pour garantir la cohérence des données entre les processus grâce à la sécurité du typage)
* **Build Tool** : `electron-vite` (support d'un build rapide et du HMR basé sur Vite)
* **UI Library** : Chakra UI (pour un layout responsive et la gestion du Dark Mode basée sur les thèmes système)

Afin d'implémenter une interface sophistiquée propre aux applications de bureau, nous avons appliqué un typage strict avec TypeScript. Cela joue un rôle crucial pour prévenir les erreurs d'incohérence de type lors de l'échange de données entre le processus principal et le processus de rendu, réduisant ainsi les coûts de débogage.

## Implémentation clé : Communication inter-processus (IPC)

Pour maintenir la sécurité et les performances d'une application Electron, la communication entre le processus principal et le processus de rendu doit être conçue de manière sécurisée. Pour des raisons de sécurité, il est recommandé de ne pas exposer directement les API Node.js au processus de rendu, mais d'utiliser un script `preload.js` et `contextBridge`.

Voici la méthode d'implémentation de la communication asynchrone utilisant `ipcMain.handle` et `ipcRenderer.invoke` :

```typescript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

/**
 * Enregistre un handler qui reçoit les requêtes du processus de rendu 
 * et retourne la version d'Electron.
 */
ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

/**
 * Utilise contextBridge pour exposer des API isolées et sécurisées 
 * à l'objet window du processus de rendu.
 */
contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
/**
 * Appelle l'API exposée pour recevoir les données de manière asynchrone.
 */
const fetchVersion = async () => {
  try {
    const version = await window.electronAPI.getVersion()
    console.log(`Electron Version: ${version}`) 
    // Expected Output: "Electron Version: 25.0.0" (varie selon la version)
  } catch (error) {
    console.error('Failed to fetch version:', error)
  }
}

fetchVersion()
```

Grâce à cette structure, il est possible d'échanger des données de manière asynchrone (Asynchronous) et sécurisée, sans exposer directement les privilèges système du processus principal au processus de rendu.

## Conception de l'évolutivité : Intégration de multiples fournisseurs de LLM

Lors du développement d'applications basées sur l'IA telles que `bolt.diy` ou `Open-LLM-VTuber`, une conception capable de supporter divers fournisseurs de LLM (Large Language Model) est indispensable. Pour accepter plus de 19 fournisseurs différents (OpenAI, Anthropic, Google Gemini, etc.), nous avons conçu une couche d'abstraction basée sur des interfaces (Interface).

Bien que chaque fournisseur possède sa propre spécification d'API (Specification), l'implémentation via l'héritage d'une interface commune offre les avantages suivants :

1. **Couplage faible (Loose Coupling)** : Séparation de la logique UI et de la logique d'appel API individuelle pour améliorer la maintenabilité.
2. **Évolutivité (Scalability)** : L'ajout d'un nouveau fournisseur ne nécessite pas de modifier la logique métier ou les composants UI existants ; il suffit d'ajouter une nouvelle implémentation de l'interface.
3. **Cohérence (Consistency)** : Tous les fournisseurs possédant la même signature de méthode, la prévisibilité lors de l'appel est accrue.

## Build et déploiement

Une fois le développement terminé, un processus de build multiplateforme (Cross-platform) est effectué pour supporter Windows, macOS et Linux. Nous utilisons `electron-builder` pour générer des exécutables (Executable) pour chaque système d'exploitation, et nous automatisons le processus de packaging de déploiement grâce au pipeline de build structuré de `electron-vite`.

Une optimisation de la configuration est nécessaire pour tenir compte des spécificités de chaque OS, telles que la configuration de la barre de menus (Menu Bar), les modes de contrôle de fenêtre (Window Control) et le comportement de la zone de notification (System Tray), afin d'offrir une expérience utilisateur optimisée sur chaque plateforme.

## Conclusion

La combinaison d'Electron, Vite, React et TypeScript offre une productivité élevée, de bonnes performances et une excellente évolutivité pour le développement d'applications de bureau. En particulier, l'optimisation de l'environnement de développement via `electron-vite` et la conception basée sur les interfaces sont des éléments clés pour construire des applications multiplateformes dotées de fonctionnalités complexes.