---
title: "UnityとAIを組み合わせた3DアクションRPG開発記"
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

## 概要

本プロジェクト「ElementalHunters」は、Unity 2022.3 LTSバージョンをベースに開発された3DアクションRPG（Role-Playing Game）です。元素間の相互作用をコアメカニズムとし、プロシージャル生成（Procedural Generation）技術とAIベースのワークフロー（Workflow）を組み合わせることで、開発効率の最大化を目指しました。特に、Model Context Protocol (MCP) を活用してUnityエディタの操作を自動化する、新しい開発プロセスの実験を行いました。

## プロシージャルダンジョン生成とリアルタイムナビゲーション

ゲームの再プレイ性（Replayability）を高めるため、ダンジョン構造はプロシージャル生成（Procedural Generation）アルゴリズムを通じて構築されています。このアルゴリズムは、部屋（Room）と通路（Corridor）のユニットをランダムに配置することで、プレイするたびに異なる構造のマップを生成します。

この過程でマップ構造がリアルタイムに変更されるため、モンスターの経路探索（Pathfinding）の問題が発生しました。これを解決するためにUnityのNavMeshシステムを導入し、マップ生成直後にランタイムNavMesh Bakingを実行することで、動的な環境下でもエージェント（Agent）が有効な経路を計算できるように実装しました。

```csharp
using UnityEngine;
using UnityEngine.AI;

/// <summary>
/// プレイヤーを追跡する敵AIロジック
/// </summary>
public class EnemyAI : MonoBehaviour
{
    [SerializeField] private Transform player; // 追跡対象であるプレイヤーのTransform
    private NavMeshAgent agent; // 経路探索のためのエージェントコンポーネント

    void Start()
    {
        // コンポーネントの参照を割り当て
        agent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        // プレイヤーの位置が有効な場合、リアルタイムで目的地を更新
        if (player != null)
        {
            // Input: Player Position
            // Output: Agent moves towards the player's current position
            agent.SetDestination(player.position);
        }
    }
}
```

## Cinemachineベースのカメラおよび視覚演出

三人称視点のアクションゲームとしての没入感を維持するため、Cinemachineパッケージを活用したカメラシステムを構築しました。`CinemachineFreeLook`コンポーネントを使用してキャラクターの周囲を回転するカメラワークを実装し、数学的な計算の複雑さを抑えつつ、スムーズなカメラトラッキング（Camera Tracking）を実現しました。

戦闘時の打撃感を最大化するために、カメラシェイク（Camera Shake）効果を適用しました。元素攻撃が命中した瞬間に特定のインパルス（Impulse）値を伝えることで画面の揺れを制御し、視覚的フィードバック（Visual Feedback）の強度を調整しました。また、パーティクルシステム（Particle System）を活用し、火、水、雷といった各元素の相互作用（例：蒸発、感電）を視覚的に表現しました。

## Unity-MCPを活用したAIワークフローの自動化

今回のプロジェクトにおける核心的な技術的試みは、Unity-MCP（Model Context Protocol）によるエディタ操作の自動化です。従来の単純なコード生成のレベルを超え、AIがUnityエディタのAPIに直接アクセスして作業を行えるよう、約50個のカスタムツール（Tools）を連携させました。

これにより、以下のような反復的なエディタ作業（Repetitive Tasks）を自動化しました：
1. **オブジェクト配置の自動化**: 特定の座標およびレイヤーに、多数のオブジェクトをルールに従って配置。
2. **プロパティの一括変更**: 特定のレイヤーに属するすべてのオブジェクトの色（Color）または材質（Material）プロパティを一括修正。
3. **シーン構成の最適化**: コマンドによる階層構造（Hierarchy）の整理およびオブジェクト管理。

このようなワークフローは、開発者がロジック設計やゲームデザインといった高次元な作業に集中できる環境を提供します。

## キャラクターモデリングおよびシェーダーの実装

キャラクターアセットには、互換性の高いVRM形式を採用しました。VRM構造を活用してキャラクターの表情（BlendShapes）とボーン（Bone）構造を制御しており、これは多様なプラットフォームへの拡張性を考慮した選択です。

グラフィックスタイルはトゥーンレンダリング（Cel-shading）を目指しました。シェーダー（Shader）をカスタムして輪郭線（Outline）と光の境界線を調整することで、3Dモデリングでありながら2Dアニメーションのような質感を実現しました。

## 技術的な限界と考慮事項

AIベースの開発環境は高い生産性を提供しますが、以下のような技術的な限界点も観察されました：

1. **コンテキストの喪失（Context Loss）**: 大規模なプロジェクトの場合、AIがプロジェクト全体のアーキテクチャや依存関係（Dependency）を完全に把握できず、不適切なコードを提案する事例が発生しました。
2. **APIバージョンの不一致（API Version Mismatch）**: Unityのバージョンアップデートに伴い、既存のAPIがDeprecated（非推奨）になることがありますが、AIが旧バージョンの構文を提案する問題が確認されました。

したがって、AIが生成した成果物に対する開発者の最終的なレビュー（Code Review）と検証段階は不可欠です。

## 結論

「ElementalHunters」プロジェクトは、Unity 2022.3 LTS環境において、プロシージャル生成、リアルタイムナビゲーション、そしてAI自動化ワークフローを統合した実験的な事例です。MCPによるエディタ制御は、開発プロセスのパラダイムを変化させる可能性を示しており、今後はより複雑なシステム設計において、AIとの協業モデルをさらに高度化していく必要があります。