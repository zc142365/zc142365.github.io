---
title: "Developing a 3D Action RPG Combining Unity and AI"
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

## Overview

This project, 'ElementalHunters', is a 3D action RPG (Role-Playing Game) developed based on Unity 2022.3 LTS. With elemental interactions as its core mechanism, the project aims to maximize development efficiency by combining procedural generation technology with an AI-driven workflow. In particular, we experimented with a new development process that automates Unity editor manipulation using the Model Context Protocol (MCP).

## Procedural Dungeon Generation and Real-time Navigation

To increase replayability, the dungeon structures were built using procedural generation algorithms. The algorithm randomly places Room and Corridor units to generate a different map structure for every playthrough.

During this process, as the map structure changes in real-time, monster pathfinding issues arose. To solve this, we implemented Unity's NavMesh system and performed runtime NavMesh baking immediately after map generation, ensuring that agents can calculate valid paths even in a dynamic environment.

```csharp
using UnityEngine;
using UnityEngine.AI;

/// <summary>
/// Enemy AI logic that tracks the player
/// </summary>
public class EnemyAI : MonoBehaviour
{
    [SerializeField] private Transform player; // The player transform to track
    private NavMeshAgent agent; // Agent component for pathfinding

    void Start()
    {
        // Assign component reference
        agent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        // Update destination in real-time if player position is valid
        if (player != null)
        {
            // Input: Player Position
            // Output: Agent moves towards the player's current position
            agent.SetDestination(player.position);
        }
    }
}
```

## Cinemachine-based Camera and Visual Direction

To maintain immersion in a third-person action game, we built a camera system using the Cinemachine package. By using the `CinemachineFreeLook` component, we implemented camera work that rotates around the character, achieving smooth camera tracking while reducing the complexity of mathematical calculations.

To maximize the sense of impact during combat, we applied camera shake effects. By delivering specific impulse values at the moment an elemental attack hits, we controlled the screen shake to adjust the intensity of visual feedback. Additionally, we used the Particle System to visually implement interactions between elements such as fire, water, and lightning (e.g., evaporation, electrocution).

## Automating AI Workflow with Unity-MCP

The core technical endeavor of this project was automating editor manipulation through Unity-MCP (Model Context Protocol). Moving beyond simple code generation, we connected approximately 50 custom tools to allow the AI to directly access the Unity editor API to perform tasks.

Through this, we automated the following repetitive tasks:
1. **Automated Object Placement**: Placing multiple objects at specific coordinates and layers according to set rules.
2. **Batch Property Modification**: Mass-modifying Color or Material properties for all objects belonging to a specific layer.
3. **Scene Hierarchy Optimization**: Organizing the Hierarchy and managing objects via commands.

This workflow provides an environment where developers can focus on high-level tasks such as logic design and game design.

## Character Modeling and Shader Implementation

For character assets, we adopted the highly compatible VRM format. By utilizing the VRM structure, we controlled character BlendShapes and bone structures, a choice made with scalability to various platforms in mind.

The graphic style aimed for cel-shading. By customizing the shader to adjust the outlines and light boundaries, we achieved a texture similar to 2D animation despite being a 3D model.

## Technical Limitations and Considerations

While the AI-based development environment offers high productivity, the following technical limitations were observed:

1. **Context Loss**: In large-scale projects, instances occurred where the AI suggested inappropriate code because it could not fully grasp the entire project architecture or dependencies.
2. **API Version Mismatch**: As Unity versions are updated, existing APIs may become deprecated, but we identified issues where the AI suggested outdated syntax.

Therefore, a final code review and verification stage by the developer is essential for AI-generated outputs.

## Conclusion

The 'ElementalHunters' project is an experimental case that integrates procedural generation, real-time navigation, and an AI-automated workflow within a Unity 2022.3 LTS environment. Editor control via MCP demonstrated the potential to shift the development process paradigm, suggesting a need to refine human-AI collaboration models when designing even more complex systems in the future.