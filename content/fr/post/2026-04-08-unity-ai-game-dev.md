---
title: "Développement d'un RPG d'action 3D combinant Unity et l'IA"
date: 2026-04-08T14:39:08+09:00
draft: false
tags:
  - Unity
  - C#
  - GameDev
  - AI
  - MCP
categories:
  - GameDev
---

## Présentation

Ce projet, intitulé 'ElementalHunters', est un RPG (Role-Playing Game) 3D développé avec Unity 2022.3 LTS. L'interaction entre les éléments constitue le mécanisme central, avec pour objectif de maximiser l'efficacité du développement en combinant des techniques de génération procédurale (Procedural Generation) et un workflow basé sur l'IA. Nous avons particulièrement expérimenté un nouveau processus de développement automatisant la manipulation de l'éditeur Unity grâce au Model Context Protocol (MCP).

## Génération procédurale de donjons et navigation en temps réel

Afin d'augmenter la rejouabilité (Replayability) du jeu, la structure des donjons a été construite via un algorithme de génération procédurale (Procedural Generation). L'algorithme place aléatoirement des unités de pièces (Room) et de couloirs (Corridor) pour générer une carte différente à chaque partie.

Dans ce processus, la modification en temps réel de la structure de la carte a engendré des problèmes de recherche de chemin (Pathfinding) pour les monstres. Pour y remédier, nous avons implémenté le système NavMesh de Unity et configuré un baking de NavMesh au runtime (Runtime NavMesh Baking) immédiatement après la génération de la carte, permettant ainsi aux agents (Agent) de calculer des chemins valides même dans un environnement dynamique.

```csharp
using UnityEngine;
using UnityEngine.AI;

/// <summary>
/// Logique de l'IA ennemie pour suivre le joueur
/// </summary>
public class EnemyAI : MonoBehaviour
{
    [SerializeField] private Transform player; // Transform du joueur à suivre
    private NavMeshAgent agent; // Composant Agent pour la recherche de chemin

    void Start()
    {
        // Assignation de la référence du composant
        agent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        // Mise à jour de la destination en temps réel si la position du joueur est valide
        if (player != null)
        {
            // Input: Player Position
            // Output: Agent moves towards the player's current position
            agent.SetDestination(player.position);
        }
    }
}
```

## Caméra basée sur Cinemachine et mise en scène visuelle

Pour maintenir l'immersion d'un jeu d'action à la troisième personne, nous avons mis en place un système de caméra utilisant le package Cinemachine. L'utilisation du composant `CinemachineFreeLook` a permis d'implémenter un mouvement de caméra rotatif autour du personnage, atteignant un suivi de caméra (Camera Tracking) fluide tout en réduisant la complexité des calculs mathématiques.

Pour maximiser la sensation d'impact lors des combats, nous avons appliqué des effets de secousse de caméra (Camera Shake). En transmettant une valeur d'impulsion (Impulse) spécifique au moment où une attaque élémentaire touche sa cible, nous avons pu contrôler les tremblements de l'écran et ajuster l'intensité du feedback visuel (Visual Feedback). De plus, nous avons utilisé le Particle System pour représenter visuellement les interactions entre les éléments (ex: évaporation, électrocution) tels que le feu, l'eau et la foudre.

## Automatisation du workflow IA via Unity-MCP

L'une des tentatives techniques majeures de ce projet est l'automatisation de la manipulation de l'éditeur via Unity-MCP (Model Context Protocol). Dépassant le simple stade de la génération de code, nous avons connecté environ 50 outils personnalisés (Tools) pour permettre à l'IA d'accéder directement aux API de l'éditeur Unity afin d'exécuter des tâches.

Grâce à cela, nous avons automatisé les tâches répétitives (Repetitive Tasks) suivantes dans l'éditeur :
1. **Automatisation du placement d'objets** : Placement de multiples objets selon des règles spécifiques sur des coordonnées et des layers donnés.
2. **Modification groupée de propriétés** : Modification massive des propriétés de couleur (Color) ou de matériau (Material) pour tous les objets appartenant à un layer spécifique.
3. **Optimisation de la configuration de la scène** : Organisation de la hiérarchie (Hierarchy) et gestion des objets via des commandes.

Ce workflow offre aux développeurs un environnement leur permettant de se concentrer sur des tâches de haut niveau telles que la conception de la logique et le game design.

## Modélisation de personnages et implémentation de shaders

Pour les assets de personnages, nous avons adopté le format VRM, reconnu pour sa grande compatibilité. En utilisant la structure VRM, nous avons contrôlé les expressions faciales (BlendShapes) et la structure des os (Bone), un choix stratégique pour assurer l'extensibilité vers diverses plateformes.

Le style graphique vise le cel-shading (Cartoon Rendering). En personnalisant le shader (Shader) pour ajuster les contours (Outline) et les limites de lumière, nous avons réussi à obtenir une texture proche de l'animation 2D malgré l'utilisation de modélisations 3D.

## Limites techniques et points de vigilance

Bien que l'environnement de développement basé sur l'IA offre une productivité élevée, les limites techniques suivantes ont été observées :

1. **Perte de contexte (Context Loss)** : Sur des projets de grande envergure, l'IA ne parvient pas toujours à saisir l'intégralité de l'architecture ou des dépendances (Dependency) du projet, ce qui peut conduire à des propositions de code inappropriées.
2. **Incohérence des versions d'API (API Version Mismatch)** : Lors des mises à jour de Unity, certaines API deviennent obsolètes (Deprecated), mais il arrive que l'IA propose une syntaxe issue d'une ancienne version.

Par conséquent, une étape de révision de code (Code Review) et de validation finale par le développeur est indispensable pour les résultats générés par l'IA.

## Conclusion

Le projet 'ElementalHunters' est un cas d'étude expérimental intégrant la génération procédurale, la navigation en temps réel et un workflow d'automatisation par IA dans un environnement Unity 2022.3 LTS. Le contrôle de l'éditeur via MCP a confirmé son potentiel à transformer le paradigme du processus de développement. À l'avenir, il sera nécessaire d'affiner les modèles de collaboration avec l'IA lors de la conception de systèmes encore plus complexes.