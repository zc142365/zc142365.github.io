---
title: "结合 Unity 与 AI 的 3D Action RPG 开发心得"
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

最近我利用 Unity 2022.3 LTS 进行了一个名为 'ElementalHunters' 的小项目。我的目标是制作一款原神风格的 3D Action RPG。虽然独自完成这种规模的游戏并不容易，但结果证明这是一次非常有趣的体验。特别是这次与以往不同的是，我不仅是在编写代码，还将 AI 深度引入到了工作流中。

首先让我纠结的是地下城结构。如果每次都制作相同的地图会很枯燥，因此我引入了 Procedural Generation（过程生成）方式。我编写了算法来随机 배치地下城的房间和走廊，但由于变量比预想的要多，地图经常会出现错乱的情况。此外，由于地图是实时变化的，还出现了怪物找不到路的问题。为了解决这个问题，我使用了 NavMesh，但需要一种在运行时重新 Bake NavMesh 的方法。关于让怪物 AI 追踪玩家的逻辑，我是参考 Unity 官方文档中的 NavMeshAgent 示例来实现的。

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

摄像机系统也是一大难题。在第三人称动作游戏中，如果摄像机跟随角色的动作显得生硬，沉浸感会瞬间消失。尝试自己编写摄像机逻辑时，数学计算变得异常复杂，最终我选择了使用 Cinemachine。通过利用 `CinemachineFreeLook` 摄像机，不仅可以实现围绕角色平滑旋转，在强调打击感的动作场景中，还能自然地加入 Camera Shake（相机抖动）效果。事实证明，使用专业的工具对“心理健康”大有裨益。

作为游戏核心的元素战斗系统是这个项目的亮点。我创建了一个火、水、雷等元素相互作用并产生蒸发或感电机制的系统，而如何通过视觉效果呈现出来至关重要。为此，我疯狂地调试了 Particle System（粒子系统）。因为只有当元素攻击命中时的特效足够华丽，才能体现出“打击感”。

本次项目中最具创新性的部分是利用 Unity-MCP 的工作流。它不仅仅停留在通过聊天机器人编写代码的层面，而是让 AI 直接操作 Unity 编辑器。通过 MCP，我连接了大约 50 个工具，可以执行诸如“在特定位置放置 10 个树木物体”或“更改此 Layer 上所有物体的颜色”之类的指令。看着 AI 瞬间处理完以前需要用鼠标一个一个点击的繁琐工作，我由衷感叹时代进步之快。将编辑器操作交给 AI 后，我可以更专注于设计游戏逻辑和趣味性。

在角色建模方面，我积极使用了 VRM 格式。VRM 在各种平台上的兼容性很好，导入 Unity 使用非常方便。在控制角色的表情和动作时，理解 VRM 的结构也提供了很大帮助。虽然通过调整 Shader 来实现卡通渲染（Cel Shading）效果花费了不少时间，但看到完成的角色在屏幕上移动时，内心充满了成就感。

当然，与 AI 协作开发并非全是优点。AI 虽然速度极快，但有时会脱离项目的整体上下文，给出一些风马牛不相及的回答。特别是 Unity 的不同版本之间 API 可能会有所差异，如果 AI 给出了旧版本的代码，修正它们又会耗费额外的时间。我深刻体会到，AI 终究只是一个极其强大的助手，最终的判断和审核必须由开发者亲自完成。

总而言之，这次项目可以看作是一次技术挑战和新工作流的实验。感觉就像是在 Unity 2022.3 LTS 稳定的环境之上，安装了一个名为 AI 的强力引擎在飞驰。我已经开始思考下一次该如何与 AI 协作，去解决更复杂的系统问题了。