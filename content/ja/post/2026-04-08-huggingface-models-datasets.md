---
title: "私のHuggingFaceモデルとデータセットまとめ"
date: 2026-04-08T15:07:12+09:00
draft: false
tags:
  - HuggingFace
  - LLM
  - Quantization
  - EXL2
  - GGUF
  - Dataset
  - FineTuning
categories:
  - AI/ML
---

# LLMの量子化からデータ蒸留まで：HuggingFaceモデルおよびデータセットアーカイブ

本技術ブログでは、HuggingFace(https://huggingface.co/Jongsim)アカウントにアップロードされた様々な大規模言語モデル(Large Language Model, LLM)とデータセットの構築目的、Quantization戦略、およびデータ蒸留(Distillation)プロセスを技術的に整理する。

## 1. モデルラインナップおよびアーキテクチャ特性

アップロードされたモデルは、大きくLlama 3ベースのモデルとQwenシリーズに区分される。各モデルは特定の目的に最適化されたWeightsを保持している。

### Llama 3シリーズ
`Llama-3-MAAL-8B-Instruct`モデルは、特定のタスク遂行のためにFine-tuningされたモデルである。ユーザー環境に合わせて選択できるよう、GPTQ(Post-Training Quantization)およびEXL2(ExLlamaV2)フォーマットで配布される。また、高スペックGPU(VRAM 80GB以上)環境でのテスト用に、Llama 3 70BモデルのEXL2バージョンも含まれている。

### Qwen 3.5 & Hereticシリーズ
最も活用度が高い`heretic`シリーズは、Qwen 3.5 MoE(Mixture of Experts)アーキテクチャをベースとしている。

* **Abliteration(拒否成分除去)技術**: モデルの過度な検閲(Censorship)を緩和するため、Weight Spaceにおいて拒否反応を誘発する特定の成分を除去する技法が適用されている。これにより、モデルが「AIとして回答するのが困難です」といった回避型の回答を減らし、より自由で直感的な回答を生成するように設計されている。
* **Opus-4.6-Distilled**: Claude 3.5/4.6 Opusモデルの推論能力を移植するために、知識蒸留(Knowledge Distillation)技法を適用したモデルである。

## 2. Quantizationフォーマット別技術比較

モデル配布時、Memory FootprintとInference Performanceの最適点を見つけるために、3つの主要なフォーマットを使用する。

### GPTQ (Post-Training Quantization)
`transformers`ライブラリとの互換性が最も高く、4ビット単位の圧縮に最適化されている。実装が標準化されているため汎用的な使用が可能だが、Bit数を細かく調整しにくいという特徴がある。

### GGUF (llama.cpp)
`llama.cpp`フレームワークで使用されるフォーマットで、CPU推論およびApple Silicon(M1/M2/M3)環境で高い効率を示す。Memory Mapping(mmap)技術を通じて、VRAM不足時にシステムRAMを活用する能力に長けている。

### EXL2 (ExLlamaV2)
GPU環境において最も精密な制御が可能なフォーマットである。EXL2の核心は**ビット単位の細かな調整(Fractional Bit-rate Control)**にある。

* **ビット精度**: GPTQが整数単位のビットを使用するのに対し、EXL2は4.2bpw、4.5bpw、4.7bpwのように小数点単位のビット(bits per weight, bpw)設定をサポートする。
* **VRAM最適化**: 例えば、利用可能なVRAMが24GBの環境でモデルサイズが25GBである場合、bpwを4.7から4.5へ微調整することで、モデルをVRAM内に完全にロード(All-in-one loading)することができる。

### bpwによる性能トレードオフ(Trade-off)分析

| bpw範囲 | メモリ効率 | 推論性能(Perplexity) | 推奨用途 |
| :--- | :--- | :--- | :--- |
| **4.0以下** | 非常に高い | 急激な性能低下が発生 | 低スペックデバイスのテスト用 |
| **4.5 ~ 5.0** | 高い | オリジナル(FP16)と微差 | **最適なスイートスポット(Sweet Spot)** |
| **6.0以上** | 低い | オリジナルとほぼ同一 | 高精度な研究およびベンチマーク用 |

## 3. データセット構築：推論能力の蒸留(Distillation)

モデルの知能は学習データの品質に直結する。単なるテキスト収集ではなく、高性能モデルの思考プロセスを学習させることに注力した。

### Claude Opus Reasoningデータセット
`claude-opus-4.6-reasoning-12k`シリーズは、最上位モデルの**段階的な思考プロセス(Chain of Thought, CoT)**を抽出して構築された。

1. **データ抽出**: Claude 3.5/4.6 Opusが複雑な問題を解決する際に生成する論理的な流れをキャプチャする。
2. **言語別分離**: 英語(`en`)と韓国語(`ko`)のデータセットを独立して構成する。
3. **フィルタリング(Filtering)**: 論理的な飛躍があるものや品質の低いデータを除去する精製プロセスを経る。

このデータセットを通じて学習されたモデルは、単なる単語予測を超え、論理的な因果関係に基づいた回答を生成する能力を備える。

### SFT(Supervised Fine-Tuning)段階別構成
モデルのエージェント(Agent)機能を強化するために、段階的なSFTデータセットを構築する。

* **Stage 1 (Reasoning)**: 論理的推論および問題解決能力の強化。
* **Stage 2 (Tools)**: Function Callingおよび外部ツールの活用能力の学習。

## 4. 実践活用ガイド (Quick Start)

### EXL2モデルの推論 (ExLlamaV2)
EXL2モデルは`exllamav2`ライブラリを使用してロードする。

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# モデルパスおよび設定のロード
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# 推論プロセスの実行
# 詳細な実装は公式ドキュメント(https://github.com/turboderp/exllamav2)を参照
```

### GGUFモデルの実行 (llama.cpp)
ターミナル環境で`llama.cpp`を通じて即座に実行可能である。

```bash
# GGUFモデル実行例
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Explain the concept of quantum entanglement." \
       -n 512 --color
```

**入出力例:**
* **Input**: `Explain the concept of quantum entanglement.`
* **Output**: (モデルの論理的な説明が出力される)

### データセットのロード (HuggingFace Datasets)
構築されたデータセットは`datasets`ライブラリを通じて即座に学習に活用できる。

```python
from datasets import load_dataset

# 韓国語推論データセットのロード
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")

# データサンプルの確認
print(f"Instruction: {dataset['train'][0]['instruction']}")
print(f"Response: {dataset['train'][0]['response']}")
```

**出力例:**
```text
Instruction: [数学の問題または論理クイズ]
Response: [段階的な思考プロセス(CoT)が含まれた正解]
```

## 5. 結論

LLM技術の発展速度に対応するため、Quantizationの効率化と高品質なデータセットの構築は不可欠である。本リポジトリのモデルとデータセットは、ローカル環境でのLLM活用度を最大化し、高性能モデルの推論能力を効率的に配布することを目標としている。継続的なアップデートを通じて、最適化されたモデルアーキテクチャを共有していく予定である。