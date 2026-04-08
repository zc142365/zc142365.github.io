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

Recently, I worked on a small project called 'ElementalHunters' using Unity 2022.3 LTS. My goal was to create a Genshin Impact-style 3D action RPG. Making a game of this scale alone was no easy feat, but it turned out to be a very rewarding experience. What set this project apart was that I didn't just focus on coding; I deeply integrated AI into my workflow.

My first major concern was the dungeon structure. I thought creating the same map every time would be boring, so I implemented a Procedural Generation approach. I wrote an algorithm to randomly arrange dungeon rooms and hallways, but it had more variables than I expected, which often led to broken maps. Furthermore, since the maps changed in real-time, I ran into an issue where monsters couldn't find their way around. To solve this, I used NavMesh, but I needed a way to re-bake the NavMesh at runtime. I implemented the logic to make the monster AI chase the player by referring to the NavMeshAgent examples in the official Unity documentation.

```csharp
using UnityEngine;
using UnityEngine.AI;

public class EnemyAI : MonoBehaviour
{
    public Transform player;
    private NavMeshAgent agent;

    void Start()
    {
        agent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        if (player != null)
        {
            agent.SetDestination(player.position);
        }
    }
}
```

The camera system was another big challenge. In a third-person action game, if the camera movement following the character feels awkward, the immersion is instantly broken. When I tried to write the camera logic myself, the mathematical calculations became too complex, so I eventually opted for Cinemachine. By using the `CinemachineFreeLook` camera, I could achieve smooth rotation around the character, and I could even naturally incorporate camera shake effects during action scenes where impact feel is crucial. It's definitely better for your mental health to use professional tools.

The elemental combat system, the core of the game, was the highlight of this project. I created a mechanism where elements like fire, water, and lightning interact to cause effects like evaporation or electrocution, and visualizing this was extremely important. I spent a massive amount of time tweaking the Particle System. For the "hit feel" to be satisfying, the effects that burst when an elemental attack lands must be spectacular.

The most innovative part of this project was the workflow utilizing Unity-MCP. Moving beyond simply chatting with a chatbot to write code, I made the AI directly manipulate the Unity editor. Through MCP, I connected about 50 different tools, which allowed me to give commands like "Place 10 tree objects at this specific location" or "Change the color of all objects on this layer." Seeing the AI handle tedious tasks in an instant—tasks that I would have previously done by clicking one by one with a mouse—made me realize how much the world has changed. By delegating editor manipulation to the AI, I could focus more on designing the game logic and the fun factor.

For character modeling, I actively utilized the VRM format. Since VRM has great compatibility across various platforms, it was easy to import into Unity. Understanding the VRM structure was also a huge help when controlling character expressions and movements. Adjusting the shaders to achieve a cel-shaded look took quite some time, but seeing the finished character move on screen was incredibly fulfilling.

Of course, developing with AI wasn't without its downsides. While AI is incredibly fast, it occasionally lost the overall context of the project and provided irrelevant answers. In particular, since APIs can vary slightly between different Unity versions, I sometimes spent extra time fixing outdated code suggested by the AI. Ultimately, I learned the hard way that AI is just a powerful assistant, and the final judgment and review must be done by the developer.

In conclusion, this project was both a technical challenge and an experiment with a new workflow. It felt like driving a powerful engine called AI on the stable foundation of Unity 2022.3 LTS. I am already thinking about how to collaborate with AI to tackle even more complex systems in my next project.