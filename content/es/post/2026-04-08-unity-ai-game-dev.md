---
title: "Desarrollo de un RPG de acción 3D combinando Unity e IA"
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

## Resumen

El proyecto 'ElementalHunters' es un RPG (Role-Playing Game) de acción 3D desarrollado sobre Unity 2022.3 LTS. Su mecánica central se basa en la interacción entre elementos, y tiene como objetivo maximizar la eficiencia del desarrollo combinando técnicas de Procedural Generation con un Workflow basado en IA. En particular, hemos experimentado con un nuevo proceso de desarrollo que automatiza la manipulación del editor de Unity utilizando el Model Context Protocol (MCP).

## Generación procedimental de mazmorras y navegación en tiempo real

Para aumentar el valor de rejugabilidad (Replayability) del juego, la estructura de las mazmorras se construyó mediante un algoritmo de Procedural Generation. El algoritmo coloca de forma aleatoria unidades de salas (Rooms) y pasillos (Corridors), generando un mapa con una estructura diferente en cada partida.

Durante este proceso, debido a que la estructura del mapa cambia en tiempo real, surgieron problemas de Pathfinding para los monstruos. Para resolver esto, implementamos el sistema NavMesh de Unity y realizamos un Runtime NavMesh Baking inmediatamente después de la generación del mapa, permitiendo que los Agent calculen rutas válidas incluso en entornos dinámicos.

```csharp
using UnityEngine;
using UnityEngine.AI;

/// <summary>
/// Lógica de la IA enemiga que persigue al jugador
/// </summary>
public class EnemyAI : MonoBehaviour
{
    [SerializeField] private Transform player; // Transform del jugador al que perseguir
    private NavMeshAgent agent; // Componente Agent para el pathfinding

    void Start()
    {
        // Asignación de referencia del componente
        agent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        // Si la posición del jugador es válida, actualiza el destino en tiempo real
        if (player != null)
        {
            // Input: Player Position
            // Output: Agent moves towards the player's current position
            agent.SetDestination(player.position);
        }
    }
}
```

## Cámara basada en Cinemachine y dirección visual

Para mantener la inmersión en un juego de acción en tercera persona, construimos un sistema de cámara utilizando el paquete Cinemachine. Implementamos un movimiento de cámara que rota alrededor del personaje mediante el componente `CinemachineFreeLook`, logrando un Camera Tracking suave y reduciendo la complejidad de los cálculos matemáticos.

Para maximizar la sensación de impacto durante el combate, aplicamos efectos de Camera Shake. Al momento de conectar un ataque elemental, enviamos un valor de Impulse específico para controlar el temblor de la pantalla, ajustando así la intensidad del Visual Feedback. Además, utilizamos el Particle System para implementar visualmente las interacciones de cada elemento (por ejemplo: evaporación, electrificación) como fuego, agua y rayos.

## Automatización del Workflow de IA utilizando Unity-MCP

El núcleo de este experimento técnico es la automatización de la manipulación del editor a través de Unity-MCP (Model Context Protocol). Yendo más allá de la simple generación de código, conectamos aproximadamente 50 Tools personalizadas para que la IA pueda acceder directamente a la API del editor de Unity y realizar tareas.

Gracias a esto, automatizamos las siguientes Repetitive Tasks del editor:
1. **Automatización de colocación de objetos**: Colocar múltiples objetos en coordenadas y capas específicas siguiendo reglas predefinidas.
2. **Cambio masivo de propiedades**: Modificar en lote las propiedades de Color o Material de todos los objetos pertenecientes a una capa específica.
3. **Optimización de la configuración de la escena**: Organización de la Hierarchy y gestión de objetos mediante comandos.

Este workflow proporciona un entorno donde el desarrollador puede concentrarse en tareas de alto nivel, como el diseño de lógica y el diseño de juego.

## Modelado de personajes e implementación de Shaders

Para los assets de los personajes, adoptamos el formato VRM por su alta compatibilidad. Utilizamos la estructura de VRM para controlar las expresiones (BlendShapes) y la estructura de los Bones, una elección pensada para la escalabilidad hacia diversas plataformas.

El estilo gráfico se orientó hacia el Cel-shading. Personalizamos el Shader para ajustar el Outline y los bordes de la luz, logrando una textura similar a la de una animación 2D a pesar de ser un modelado 3D.

## Limitaciones técnicas y consideraciones

Aunque el entorno de desarrollo basado en IA ofrece una alta productividad, se observaron las siguientes limitaciones técnicas:

1. **Context Loss (Pérdida de contexto)**: En proyectos de gran escala, la IA no siempre logra comprender completamente la arquitectura o las Dependency del proyecto total, lo que resulta en propuestas de código inadecuadas.
2. **API Version Mismatch (Desajuste de versión de API)**: Con las actualizaciones de Unity, algunas APIs existentes pueden quedar Deprecated, pero se identificó que la IA a veces sugiere sintaxis de versiones antiguas.

Por lo tanto, la revisión final (Code Review) y la etapa de validación por parte del desarrollador sobre los resultados generados por la IA son esenciales.

## Conclusión

El proyecto 'ElementalHunters' es un caso experimental que integra Procedural Generation, navegación en tiempo real y un workflow de automatización por IA en un entorno de Unity 2022.3 LTS. El control del editor mediante MCP confirmó el potencial de cambiar el paradigma del proceso de desarrollo, y será necesario sofisticar el modelo de colaboración con la IA al diseñar sistemas más complejos en el futuro.