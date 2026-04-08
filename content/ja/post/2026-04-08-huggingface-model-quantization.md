---
title: "HuggingFaceにLLMモデルを量子化してデータセットを共有する"
date: 2026-04-08T14:49:27+09:00
draft: false
tags:
  - HuggingFace
  - LLM
  - Quantization
  - EXL2
  - GGUF
  - GPTQ
  - Dataset
categories:
  - AI/ML
---

## 概要

大規模言語モデル（Large Language Model, LLM）のパラメータ数が増加するにつれ、ローカル環境での推論におけるビデオメモリ（Video RAM, VRAM）占有率の問題が深刻化しています。これを解決するために、モデルの重みを低いビット（Bit）に圧縮する量子化（Quantization）技術が不可欠となっています。本記事では、HuggingFaceに公開した13種類の量子化モデルと8種類の学習データセットの構築プロセス、および各量子化フォーマットの技術的特性について説明します。

## 量子化フォーマット別の技術的特性

ユーザーのハードウェア環境や推論エンジンによって最適なフォーマットが異なるため、多様な量子化方式（Quantization Method）を適用して配布しています。

### GPTQおよびAWQ
**GPTQ(Generative Pre-trained Transformer Quantization)**は、4ビット量子化の標準的な手法であり、事後学習量子化（Post-Training Quantization, PTQ）を通じて安定した性能を提供します。`transformers`ライブラリとの互換性が高く、アクセシビリティに優れています。
**AWQ(Activation-aware Weight Quantization)**は、重みの重要度を考慮して量子化誤差を最小限に抑えます。活性化値（Activation）に基づいて重要な重みを保護することで、GPTQと比較して低いパープレキシティ（Perplexity）を維持し、モデルの知能低下を防ぎます。

### EXL2 (ExLlamaV2)
**EXL2**は、`exllamav2`エンジンを使用するユーザー向けのフォーマットで、ビットあたりの重み（Bits Per Weight, bpw）を非常に細かく調整できるのが特徴です。VRAM容量の限界に合わせてモデルを最適化できます。例えば、Qwenシリーズの量子化において、2.55、4.2、4.5、4.7、5.0bpwなど微細な単位でビット設定を提供することで、利用可能なメモリ内で最大限の性能を引き出せるよう設計されています。

### GGUF (GPT-Generated Unified Format)
**GGUF**は、`llama.cpp`ライブラリに最適化されたフォーマットです。GPU VRAMが不足している環境でも、CPUとシステムメモリ（RAM）を組み合わせて使用するハイブリッド推論（Hybrid Inference）が可能です。特にApple Silicon（M1/M2/M3など）ベースのMac環境で高い効率を発揮します。

## 量子化モデルの構築および特殊モデル

### QwenおよびLlama-3シリーズ
Qwen2.5-32B、72BおよびQwen3.5-35Bモデルを対象に量子化を行いました。これらのモデルは高いパラメータ密度を持っているため、量子化時に発生する知能の低下が比較的少なく観察されました。Llama-3モデルについては、多様な量子化フォーマット間の性能比較を行うためのベンチマークリファレンスとして活用されています。

### Abliteratedモデル
`heretic/abliterated`シリーズは、モデルの拒絶傾向（Refusal tendency）を制御するために設計されました。モデルが回答を回避する際に発生する特定のベクトル（Vector）を数学的に除去することで、倫理的・形式的な制約による回答拒否現象を減らし、より直感的な応答を生成するように実装されています。

## データセット構築戦略

モデルの性能向上を目指し、以下の2つの戦略でデータセットを構築しました。

### Distillationデータセット
Claude 3.5 Opusのような高性能モデルを活用し、推論プロセス（Reasoning Process）を精緻に抽出したデータセットです。韓国語と英語を含め、計12,000個のサンプルで構成されており、段階的な思考プロセス（Chain-of-Thought, CoT）を含んでいるため、モデルの論理的推論能力を学習させるのに最適化されています。

### SFT(Supervised Fine-Tuning)データセット
モデルの基礎能力および機能遂行能力を強化するために、大規模なSFTデータセットを構築しました。
- **stage1-reasoning**: 1.3M（130万）個のサンプルで構成され、モデルの基礎的な論理推論能力の確保に集中しています。
- **stage2-tools**: 350k（35万）個のサンプルで構成され、外部ツールの呼び出し（Tool Calling）および関数実行能力を学習させる用途で使用されます。

## 技術的な実装例

### 1. ExLlamaV2を利用したEXL2モデルのロード
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

# EXL2設定のロードおよびモデルインスタンスの生成
# モデルパス: heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw
config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)

# Input: Config object
# Output: Loaded EXL2 model instance
```

### 2. llama.cppを利用したGGUFモデルの実行
```bash
# GGUFモデルを利用したCLI推論の実行
# -m: モデルファイルパス, -n: 生成トークン数
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"

# Input: Prompt string
# Output: Generated text response via CPU/GPU hybrid inference
```

### 3. Transformersを利用したGPTQ/AWQモデルのロード
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# GPTQモデルのロード設定
model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)

# device_map="auto"を通じて利用可能なGPUメモリにモデルを分散配置
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Input: Tokenized text
# Output: Model prediction
```

## まとめ

本プロジェクトは、ローカル環境でのLLM駆動の効率を最大化するために、量子化フォーマットの多様性とデータセットの質的レベルを同時に確保することを目標としました。特にEXL2の細かなbpw調整機能と、高性能モデルに基づいたDistillationデータセットは、限られたリソース内でモデルの性能を最大限に引き出すことに寄与します。今後は、より細分化されたビット設定と大規模なデータセットのアップデートを通じて、継続的なモデル配布を行う予定です。