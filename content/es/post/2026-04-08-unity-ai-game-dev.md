---
title: "Crónica de desarrollo de un RPG de acción 3D combinando Unity e IA"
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

Últimamente, he estado trabajando en un pequeño proyecto llamado 'ElementalHunters' utilizando Unity 2022.3 LTS. Mi objetivo era crear un RPG de acción 3D al estilo Genshin Impact. No fue fácil crear un juego de esta escala yo solo, pero al final fue una experiencia muy divertida. Lo que más marcó la diferencia esta vez es que no solo me limité a programar, sino que integré la IA profundamente en mi flujo de trabajo.

Lo primero que me preocupó fue la estructura de las mazmorras. Pensé que crear siempre el mismo mapa sería aburrido, así que implementé un método de Procedural Generation. Diseñé un algoritmo para colocar salas y pasillos de forma aleatoria, pero esto tuvo más variables de las que esperaba y el mapa solía corromperse con frecuencia. Además, como el mapa cambiaba en tiempo real, surgió el problema de que los monstruos no encontraban el camino. Para solucionar esto, utilicé NavMesh, pero necesité un método para realizar el Bake del NavMesh en tiempo de ejecución. Implementé la lógica para que la IA de los monstruos persiguiera al jugador basándome en el ejemplo de NavMeshAgent de la documentación oficial de Unity.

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

El sistema de cámara también fue un gran desafío. En un juego de acción en tercera persona, si el movimiento de la cámara al seguir al personaje es antinatural, la inmersión se rompe por completo. Intenté escribir mi propia lógica de cámara, pero los cálculos matemáticos se volvieron demasiado complejos, así que terminé usando Cinemachine. Al utilizar la cámara `CinemachineFreeLook`, pude rotar suavemente alrededor del personaje y, en escenas de acción donde el impacto es crucial, incluso añadir efectos de Camera Shake de forma natural. Definitivamente, usar herramientas profesionales es mejor para la salud mental.

El sistema de combate elemental, el núcleo del juego, fue la joya de este proyecto. Creé un mecanismo donde elementos como fuego, agua y electricidad interactúan entre sí para causar evaporación o electrocución, y mostrar esto visualmente era fundamental. Pasé muchísimo tiempo ajustando el Particle System. Para que el combate se sienta satisfactorio, los efectos que estallan cuando un ataque elemental impacta deben ser espectaculares.

Lo más innovador de este proyecto fue el flujo de trabajo utilizando Unity-MCP. Más allá de simplemente chatear con un chatbot para escribir código, hice que la IA manipulara directamente el editor de Unity. A través de MCP, conecté unos 50 tools, lo que me permitió dar órdenes como "coloca 10 objetos de árboles en esta posición específica" o "cambia el color de todos los objetos en esta capa". Ver cómo la IA procesaba en un instante tareas tediosas que antes me obligaban a hacer clic uno por uno con el ratón me hizo pensar que realmente vivimos en un gran mundo. Al delegar la manipulación del editor a la IA, pude concentrarme más en diseñar la lógica y la diversión del juego.

En la parte de modelado de personajes, utilicé activamente el formato VRM. El formato VRM tiene una excelente compatibilidad con diversas plataformas, lo que facilitó su importación y uso en Unity. Comprender la estructura de VRM fue de gran ayuda incluso en el proceso de controlar las expresiones y movimientos del personaje. Ajustar los shaders para lograr un estilo de cartoon rendering tomó bastante tiempo, pero ver al personaje terminado moviéndose en pantalla fue muy gratificante.

Por supuesto, desarrollar con IA no tiene solo ventajas. Aunque la IA es muy rápida, a veces perdía el contexto general del proyecto y daba respuestas erróneas. Especialmente, dado que la API puede variar ligeramente según la versión de Unity, a veces perdía tiempo corrigiendo código que la IA me sugería con métodos antiguos. Al final, me di cuenta de que la IA es solo un asistente muy poderoso, y que el juicio y la revisión final deben recaer directamente en mí como desarrollador.

En conclusión, este proyecto fue tanto un desafío técnico como un experimento con un nuevo flujo de trabajo. Fue como conducir con un motor potente llamado IA sobre la base estable de Unity 2022.3 LTS. Ya estoy pensando en cómo colaborar con la IA para resolver sistemas más complejos en el futuro.