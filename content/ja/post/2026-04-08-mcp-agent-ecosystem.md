---
title: "MCPでAIエージェントのエコシステムを構築する"
date: 2026-04-08T14:36:59+09:00
draft: false
tags:
  - MCP
  - AI
  - Agent
  - Python
  - FastAPI
categories:
  - AI/ML
---

## 概要

AIエージェント（AI Agent）の性能は、単に言語モデル（LLM）の推論能力だけに依存するものではありません。エージェントが外部環境と相互作用しながら実質的なタスクを遂行するためには、ファイルシステムへのアクセス、コード実行、ウェブブラウジングなど、多様なツール（Tool）との連携が不可欠です。従来の方法では、サービスごとに個別のAPIインターフェースを設計してエージェントに接続するという手間がありましたが、Anthropicが発表したMCP（Model Context Protocol）を通じて、これらの問題を標準化された方法で解決できるようになりました。

MCPは、AIモデルと外部データソース、ツール間の通信規格を統一する標準プロトコルです。これはハードウェアのUSB（Universal Serial Bus）ポートのような役割を果たし、規格に合わせたサーバーを接続するだけで、即座にエージェントの機能を拡張できる環境を提供します。

## アーキテクチャと拡張性

本プロジェクトでは、MCPをベースにGit、Docker、File System、Browser、Shellなど、多様なMCPサーバーを統合してエージェントのエコシステムを構築しました。構築の結果、計17個のMCPサーバーを運用し、エージェントが活用可能なツールの数を117個以上に拡張することに成功しました。

ツールの数が急激に増加することに伴って発生する「コンテキストウィンドウ（Context Window）の飽和」および「ツール選択エラー（Tool Selection Error）」の問題を解決するために、以下のような階層構造を設計しました。

1.  **Protocol Layer**: MCPを通じたツールおよびデータソースの標準接続
2.  **Retrieval Layer (ScaleMCP)**: ハイブリッド検索ベースの動的なツール選択
3.  **Abstraction Layer (LiteLLM)**: モデルプロバイダー（Provider）に依存しないインターフェースの提供
4.  **Memory Layer (mem0 & ChromaDB)**: ユーザーのコンテキストを維持するための長期記憶ストレージ
5.  **Service Layer (FastAPI)**: OpenAI互換APIサーバーの提供

## コア実装

### 1. ScaleMCP: ハイブリッド検索ベースのツール選択

ツールの数が膨大になると、すべてのツールの仕様（Specification）をプロンプトに含めることが不可能になります。これを解決するために、RAG（Retrieval-Augmented Generation）の概念をツール選択プロセスに導入したScaleMCPを実装しました。

単純なセマンティック検索（Semantic Search）は意味的な類似性にのみ依存するため、特定のキーワードを含むツールを見落とす場合があります。これを補完するために、セマンティック検索70%とキーワード検索（Keyword Search）30%を組み合わせたハイブリッド検索（Hybrid Search）方式を採用しました。これにより、ツールの数が増加しても検索精度を安定して維持することができました。

### 2. LiteLLMによるモデルの抽象化

特定のモデルへの依存（Dependency）を脱却するために、LiteLLMを使用してバックエンドを抽象化しました。これにより、コードの修正なしにOpenAI、Ollama、llama.cppなど、多様なモデルエンジンを切り替えられる柔軟性を確保しました。

```python
from litellm import completion

# モデル名の変更だけで、OpenAIからローカルのOllama環境へ即座に切り替え可能
# input: {"content": "こんにちは?", "role": "user"}
# output: LLMのレスポンスオブジェクト (OpenAI規格に準拠)
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "こんにちは?", "role": "user"}]
)
```

### 3. 長期記憶システム (Long-term Memory)

エージェントの継続性を保証するために、mem0とChromaDBを組み合わせた記憶システムを構築しました。ユーザーの会話コンテキストや特徴的な情報を抽出してベクトルデータベース（Vector Database）であるChromaDBに保存し、クエリ時に関連するコンテキストを再構成してプロンプトに注入する方式です。これにより、過去の作業履歴やユーザーの好みを反映したパーソナライズされた応答が可能になります。

## パフォーマンスと結果

構築されたシステムは、FastAPIをベースにOpenAI互換APIサーバーの形式でデプロイされました。OpenAI APIの規格を遵守することで、既存の多様なLLMライブラリやフレームワークを修正なしで即座に統合できる互換性を確保しました。

| 区分 | 適用技術 | 主な役割 |
| :--- | :--- | :--- |
| **Protocol** | MCP | ツールおよびデータの接続標準化 |
| **Search** | Hybrid (Semantic 70% + Keyword 30%) | ツール選択精度の最適化 |
| **Model Interface** | LiteLLM | モデル切り替えの柔軟性確保 |
| **Memory** | mem0 + ChromaDB | ユーザーコンテキストおよび長期記憶の保存 |
| **Serving** | FastAPI | OpenAI互換APIの提供 |

## まとめ

AIエージェントのエコシステム構築の核心は、モデルの性能を超えて、ツール（Tool）、記憶（Memory）、そしてモデル間の柔軟な切り替え（Model Agnostic）をどのように設計するかにかかっています。MCPという標準プロトコルの登場は、エージェントが外部世界と相互作用する方法を、より体系的かつ拡張可能なものへと変化させています。