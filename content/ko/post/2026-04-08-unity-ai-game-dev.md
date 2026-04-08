---
title: "Unity와 AI를 결합한 3D 액션 RPG 개발기"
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

## 개요

본 프로젝트 'ElementalHunters'는 Unity 2022.3 LTS 버전을 기반으로 개발된 3D 액션 RPG(Role-Playing Game)입니다. 원소 간 상호작용을 핵심 메커니즘으로 하며, 절차적 생성(Procedural Generation) 기술과 AI 기반의 워크플로우(Workflow)를 결합하여 개발 효율성을 극대화하는 것을 목표로 합니다. 특히 Model Context Protocol(MCP)을 활용하여 Unity 에디터 조작을 자동화하는 새로운 개발 프로세스를 실험하였습니다.

## 절차적 던전 생성 및 실시간 내비게이션

게임의 재플레이 가치(Replayability)를 높이기 위해 던전 구조는 절차적 생성(Procedural Generation) 알고리즘을 통해 구축되었습니다. 알고리즘은 방(Room)과 복도(Corridor) 유닛을 무작위로 배치하여 매 플레이마다 다른 구조의 맵을 생성합니다.

이 과정에서 맵의 구조가 실시간으로 변경됨에 따라, 몬스터의 경로 탐색(Pathfinding) 문제가 발생하였습니다. 이를 해결하기 위해 Unity의 NavMesh 시스템을 도입하였으며, 맵 생성 직후 런타임 내비메시 베이킹(Runtime NavMesh Baking)을 수행하여 동적인 환경에서도 에이전트(Agent)가 유효한 경로를 계산할 수 있도록 구현하였습니다.

```csharp
using UnityEngine;
using UnityEngine.AI;

/// <summary>
/// 플레이어를 추적하는 적 AI 로직
/// </summary>
public class EnemyAI : MonoBehaviour
{
    [SerializeField] private Transform player; // 추적 대상인 플레이어 트랜스폼
    private NavMeshAgent agent; // 경로 탐색을 위한 에이전트 컴포넌트

    void Start()
    {
        // 컴포넌트 참조 할당
        agent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        // 플레이어 위치가 유효할 경우 실시간으로 목적지 업데이트
        if (player != null)
        {
            // Input: Player Position
            // Output: Agent moves towards the player's current position
            agent.SetDestination(player.position);
        }
    }
}
```

## Cinemachine 기반의 카메라 및 시각적 연출

3인칭 액션 게임의 몰입감을 유지하기 위해 Cinemachine 패키지를 활용한 카메라 시스템을 구축하였습니다. `CinemachineFreeLook` 컴포넌트를 사용하여 캐릭터 주위를 회전하는 카메라 워크를 구현하였으며, 수학적 계산의 복잡도를 낮추면서도 부드러운 카메라 트래킹(Camera Tracking)을 달성하였습니다.

전투 시 타격감을 극대화하기 위해 카메라 쉐이크(Camera Shake) 효과를 적용하였습니다. 원소 공격이 적중하는 시점에 특정 임펄스(Impulse) 값을 전달하여 화면의 흔들림을 제어함으로써, 시각적 피드백(Visual Feedback)의 강도를 조절하였습니다. 또한, 파티클 시스템(Particle System)을 활용하여 불, 물, 번개 등 각 원소의 상호작용(예: 증발, 감전)을 시각적으로 구현하였습니다.

## Unity-MCP를 활용한 AI 워크플로우 자동화

이번 프로젝트의 핵심적인 기술적 시도는 Unity-MCP(Model Context Protocol)를 통한 에디터 조작 자동화입니다. 기존의 단순한 코드 생성 수준을 넘어, AI가 Unity 에디터의 API에 직접 접근하여 작업을 수행할 수 있도록 약 50개의 커스텀 도구(Tools)를 연결하였습니다.

이를 통해 다음과 같은 반복적인 에디터 작업(Repetitive Tasks)을 자동화하였습니다:
1. **오브젝트 배치 자동화**: 특정 좌표 및 레이어에 다수의 오브젝트를 규칙에 따라 배치.
2. **속성 일괄 변경**: 특정 레이어에 속한 모든 오브젝트의 색상(Color) 또는 재질(Material) 속성을 일괄 수정.
3. **씬 구성 최적화**: 명령어를 통한 계층 구조(Hierarchy) 정리 및 오브젝트 관리.

이러한 워크플로우는 개발자가 로직 설계 및 게임 디자인과 같은 고차원적인 작업에 집중할 수 있는 환경을 제공합니다.

## 캐릭터 모델링 및 셰이더 구현

캐릭터 에셋은 호환성이 높은 VRM 형식을 채택하였습니다. VRM 구조를 활용하여 캐릭터의 표정(BlendShapes)과 본(Bone) 구조를 제어하였으며, 이는 다양한 플랫폼으로의 확장성을 고려한 선택입니다.

그래픽 스타일은 카툰 렌더링(Cel-shading)을 지향하였습니다. 셰이더(Shader)를 커스텀하여 외곽선(Outline)과 빛의 경계면을 조절함으로써, 3D 모델링임에도 불구하고 2D 애니메이션과 같은 질감을 구현하였습니다.

## 기술적 한계 및 고려 사항

AI 기반 개발 환경은 높은 생산성을 제공하지만, 다음과 같은 기술적 한계점이 관찰되었습니다:

1. **컨텍스트 손실(Context Loss)**: 대규모 프로젝트의 경우, AI가 전체 프로젝트의 아키텍처나 의존성(Dependency)을 완전히 파악하지 못해 부적절한 코드를 제안하는 사례가 발생하였습니다.
2. **API 버전 불일치(API Version Mismatch)**: Unity의 버전 업데이트에 따라 기존 API가 Deprecated(사용 중단)되는 경우가 있으나, AI가 구버전의 문법을 제안하는 문제가 확인되었습니다.

따라서 AI가 생성한 결과물에 대한 개발자의 최종 검토(Code Review)와 검증 단계는 필수적입니다.

## 결론

'ElementalHunters' 프로젝트는 Unity 2022.3 LTS 환경에서 절차적 생성, 실시간 내비게이션, 그리고 AI 자동화 워크플로우를 통합한 실험적 사례입니다. MCP를 통한 에디터 제어는 개발 프로세스의 패러다임을 변화시킬 수 있는 가능성을 확인시켜 주었으며, 향후 더욱 복잡한 시스템 설계 시 AI와의 협업 모델을 고도화할 필요가 있습니다.
