---
title: "私のGitHubプロジェクトまとめ：オープンソース・ポートフォリオ"
date: 2026-04-08T15:06:23+09:00
draft: false
tags:
  - GitHub
  - OpenSource
  - Portfolio
  - Python
  - TypeScript
categories:
  - Portfolio
---

# GitHubプロジェクトアーカイブ：技術的挑戦と問題解決の記録

GitHubリポジトリは、単なるコードの保管場所ではありません。特定の技術的課題を定義し、それを解決するために遂行したエンジニアリングプロセスの記録です。本記事では、LLM (Large Language Model) の最適化、インフラの自動化、そしてシステムユーティリティの開発を中心に進めてきた主要プロジェクトの技術的アーキテクチャと実装の詳細をまとめます。

## 1. AI & LLM: モデルの最適化とライブラリのカスタマイズ

最近のプロジェクトの核は、LLMのローカル環境での動作および推論効率の最大化に集中しています。単にAPIを呼び出すレベルを超え、モデルの重みを直接制御し、ライブラリの内部ロジックを修正するプロセスを含んでいます。

### Local-LLM-Finetune-Journey: モデルの量子化およびファインチューニング
このプロジェクトは、限られたハードウェアリソース内で高性能なコーディングモデルを動作させるための最適化パイプラインを構築することを目的としています。

*   **Base Model**: Qwen2.5 32B Coder
*   **Optimization Process**:
    1.  **Llamafied**: モデルアーキテクチャをLlama構造と互換性があるように変換。
    2.  **QDora (Orpo, Hermes)**: データセットに基づいたFine-tuningを通じて、特定ドメインの性能を向上。
    3.  **Quantization**: GPTQ (Generalized Post-Training Quantization) アルゴリズムを適用し、INT4精度で量子化を実行。
*   **結果**: モデルのパラメータサイズを削減してVRAM (Video RAM) の占有率を抑えつつ、推論性能 (Perplexity) の損失を最小限に留める最適なバランスを導き出しました。

### qwen-image-diffusers-patch: オープンソースライブラリのパッチ
`diffusers` ライブラリの使用中に発生するパス参照エラーおよびローディングロジックのボトルネックを解決するためのプロジェクトです。

*   **問題定義**: 特定の環境において、`pipeline_loading_utils.py` 内のファイルローディングロジックが例外を発生させたり、非効率なI/Oを引き起こしたりする。
*   **解決方法**: ライブラリのソースコードを直接分析し、ロジックを修正するパッチ (Patch) を適用しました。
*   **意義**: 外部ライブラリをブラックボックスとして扱うのではなく、内部実装 (Implementation) を直接修正してランタイムエラーを解決するというエンジニアリング的アプローチを採用しました。

### yolo-ollama-flet-gui: AIモデル制御インターフェース
CLI (Command Line Interface) 環境の高いハードルを下げるため、PythonベースのGUI (Graphical User Interface) を実装しました。

*   **Stack**: Python, Flet (Flutter-based framework)
*   **Core Logic**: YOLO (You Only Look Once) 物体検出モデルとOllama LLMエンジンをバックエンドで制御し、ユーザーの入力に応じてモデルの実行および結果出力を可視化します。
*   **目標**: 技術的な複雑さを抽象化し、ユーザーエクスペリエンス (UX) を改善することに重点を置きました。

## 2. Infrastructure & DevOps: IaCおよび管理の自動化

インフラ管理の核心は、ヒューマンエラー (Human Error) を防ぎ、すべての設定をコードで管理することで再現性を確保することにあります。

### portainer-fork: UIカスタマイズによるワークフローの最適化
DockerおよびKubernetesの管理ツールであるPortainerの機能を拡張するためのフォーク (Fork) プロジェクトです。

*   **技術スタック**: TypeScript, Go
*   **実装目的**: 既存UIのオーバーヘッドを削減し、特定の運用環境に最適化されたダッシュボードおよびワークフローを実装するために、直接ソースコードを修正しました。
*   **学習効果**: オープンソースプロジェクトのアーキテクチャを分析し、大規模なコードベースに貢献 (Contribution) できる能力を習得しました。

### IaCおよびコンテナの最適化 (CF_Service_Infra & CM_ott_Dockerfile)
インフラ構築の自動化とデプロイ効率を高めるためのプロジェクトです。

*   **AWS CloudFormation**: プライベートクラウドインフラを宣言的 (Declarative) に定義して構築することで、インフラの一貫性を維持しました。
*   **Dockerfile Optimization**: Spring Bootアプリケーションのデプロイ用Dockerfileを作成する際、マルチステージビルド (Multi-stage Build) を適用して最終的なイメージサイズを軽量化し、セキュリティを強化しました。

### Easy-GPU-PV-KoreanGuide: システム設定の自動化
Windows Hyper-V環境においてGPU Paravirtualization (GPU-PV) を設定する複雑なプロセスを自動化しました。

*   **実装方式**: PowerShellスクリプトを作成し、複雑なレジストリおよび設定プロセスを単一のコマンドで実行できるように実装しました。
*   **価値**: 技術ドキュメントのアクセシビリティを高め、設定プロセスにおける手動作業を最小限に抑えることで、環境構築時間を短縮しました。

## 3. Automation & Utilities: 反復作業のコード化

開発および運用プロセスで発生する反復的なタスクを自動化し、生産性を高めることに注力しました。

| プロジェクト名 | 技術スタック | 主要機能および実装内容 |
| :--- | :--- | :--- |
| `product_url_crawler` | Python, Selenium | Webブラウザの自動化によるURLデータの収集および抽出 |
| `keyboard_mouse_listener` | Python, pynput | OSレベルの入力イベントを検知するシステムリスナーの実装 |
| `SimpleVirtualBackground` | Python, Electron, UnityCaptureFilter | 仮想ウェブカメラフレームをキャプチャし、リアルタイムで映像背景を処理するデスクトップアプリ |

## 結論：持続可能なエンジニアリングのための記録

GitHubリポジトリの運用は、単にコードをアップロードする行為を超え、以下の3つの観点からの戦略的な活動を含みます。

1.  **Documentation (ドキュメント化)**: 過去の意思決定の根拠を記録することで、技術的負債を防ぎ、保守性を高めます。
2.  **Contribution (貢献)**: 解決した問題をオープンソースとして共有することで、コミュニティの課題解決コストを下げます。
3.  **Growth (成長)**: コードを公開することでコード品質を強制し、体系的なREADMEの作成を通じて技術コミュニケーション能力を養います。

本アーカイブは、今後取り組む技術的挑戦の土台となり、継続的なアップデートを通じて拡張していく予定です。