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

Récemment, j'ai travaillé sur un petit projet intitulé 'ElementalHunters' en utilisant Unity 2022.3 LTS. Mon objectif était de créer un RPG d'action 3D dans le style de Genshin Impact. Créer un jeu de cette envergure en solo n'était pas une mince affaire, mais l'expérience a été extrêmement enrichissante. La grande différence cette fois-ci, c'est que je ne me suis pas contenté de coder ; j'ai intégré l'IA profondément dans mon workflow.

Ma première préoccupation a été la structure du donjon. Pour éviter la monotonie de cartes toujours identiques, j'ai adopté une approche de génération procédurale (Procedural Generation). J'ai conçu un algorithme pour placer aléatoirement les salles et les couloirs, mais cela a généré plus de variables que prévu, entraînant souvent des erreurs de génération de maps. De plus, comme la carte changeait en temps réel, les monstres se perdaient. Pour résoudre ce problème, j'ai utilisé NavMesh, mais il a fallu implémenter un système de "Bake" du NavMesh au runtime. Pour la logique permettant aux monstres de poursuivre le joueur, je me suis inspiré des exemples NavMeshAgent de la documentation officielle de Unity.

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

Le système de caméra était également un défi majeur. Dans un jeu d'action à la troisième personne, si le mouvement de la caméra qui suit le personnage est maladroit, l'immersion est instantanément brisée. En essayant de coder ma propre logique de caméra, les calculs mathématiques sont devenus trop complexes, j'ai donc fini par utiliser Cinemachine. Grâce à la caméra `CinemachineFreeLook`, j'ai pu obtenir des rotations fluides autour du personnage tout en intégrant naturellement des effets de camera shake lors des scènes d'action, là où le ressenti de l'impact est crucial. Utiliser des outils professionnels est définitivement meilleur pour la santé mentale.

Le cœur du jeu, le système de combat élémentaire, était la pièce maîtresse de ce projet. J'ai créé un mécanisme où les éléments comme le feu, l'eau et la foudre interagissent entre eux pour provoquer des réactions comme l'évaporation ou l'électrocution, et la représentation visuelle de cela était primordiale. J'ai passé énormément de temps sur le Particle System. Pour que le "feeling" du combat soit satisfaisant, les effets visuels lors de l'impact des attaques élémentaires doivent être spectaculaires.

L'innovation la plus marquante de ce projet a été le workflow utilisant Unity-MCP. Au-delà du simple fait de discuter avec un chatbot pour écrire du code, j'ai fait en sorte que l'IA puisse manipuler directement l'éditeur Unity. Via MCP, j'ai connecté environ 50 outils, ce qui permettait de donner des commandes telles que "Place 10 objets arbres à cet emplacement" ou "Change la couleur de tous les objets de ce layer". Voir l'IA traiter instantanément des tâches répétitives qui m'auraient demandé des heures de clics manuels m'a fait réaliser à quel point le monde a évolué. En déléguant la manipulation de l'éditeur à l'IA, j'ai pu me concentrer davantage sur la conception de la logique et du plaisir de jeu.

Pour la partie modélisation des personnages, j'ai activement utilisé le format VRM. Le format VRM offre une excellente compatibilité entre diverses plateformes, ce qui facilite son importation dans Unity. Comprendre la structure de VRM m'a beaucoup aidé lors du contrôle des expressions et des mouvements des personnages. Ajuster les shaders pour obtenir un rendu cartoon (cel-shading) a pris pas mal de temps, mais voir le personnage final s'animer à l'écran était très gratifiant.

Bien sûr, développer avec l'IA n'a pas que des avantages. L'IA est extrêmement rapide, mais elle perd parfois le contexte global du projet et propose des réponses hors sujet. En particulier, comme les API peuvent légèrement varier selon les versions de Unity, il m'arrivait de perdre du temps à corriger du code obsolète suggéré par l'IA. J'ai réalisé avec force que l'IA n'est qu'un assistant très puissant, et que le jugement final et la révision doivent impérativement revenir au développeur.

En conclusion, ce projet a été à la fois un défi technique et une expérimentation de nouveaux workflows. J'ai eu l'impression de piloter un moteur puissant nommé IA sur la base stable de Unity 2022.3 LTS. Je réfléchis déjà à la manière dont je pourrai collaborer avec l'IA pour résoudre des systèmes encore plus complexes la prochaine fois.