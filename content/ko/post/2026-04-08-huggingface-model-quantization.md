---
title: "HuggingFace에 LLM 모델 양자화하고 데이터셋 공유하기"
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

## 개요

대규모 언어 모델(Large Language Model, LLM)의 파라미터 수가 증가함에 따라 로컬 환경에서의 추론을 위한 비디오 메모리(Video RAM, VRAM) 점유율 문제가 심화되고 있습니다. 이를 해결하기 위해 모델의 가중치를 낮은 비트(Bit)로 압축하는 양자화(Quantization) 기술이 필수적으로 요구됩니다. 본 글에서는 HuggingFace에 배포된 13종의 양자화 모델과 8종의 학습 데이터셋의 구축 과정 및 각 양자화 포맷의 기술적 특성을 설명합니다.

## 양자화 포맷별 기술적 특성

사용자의 하드웨어 환경과 추론 엔진에 따라 최적의 포맷이 다르므로, 다양한 양자화 방식(Quantization Method)을 적용하여 배포합니다.

### GPTQ 및 AWQ
**GPTQ(Generative Pre-trained Transformer Quantization)**는 4비트 양자화의 표준적인 방식으로, 사후 학습 양자화(Post-Training Quantization, PTQ)를 통해 안정적인 성능을 제공합니다. `transformers` 라이브러리와의 호환성이 높아 접근성이 우수합니다.
**AWQ(Activation-aware Weight Quantization)**는 가중치의 중요도를 고려하여 양자화 오차를 최소화합니다. 활성화 값(Activation)을 기반으로 중요한 가중치를 보호함으로써 GPTQ 대비 낮은 퍼플렉서티(Perplexity)를 유지하며 모델의 지능 저하를 방지합니다.

### EXL2 (ExLlamaV2)
**EXL2**는 `exllamav2` 엔진을 사용하는 유저를 위한 포맷으로, 비트당 가중치(Bits Per Weight, bpw)를 매우 세밀하게 조절할 수 있는 것이 특징입니다. VRAM 용량 한계치에 맞춰 모델을 최적화할 수 있습니다. 예를 들어, Qwen 시리즈 양자화 시 2.55, 4.2, 4.5, 4.7, 5.0bpw 등 미세한 단위로 비트 설정을 제공하여 가용 메모리 내에서 최대 성능을 도출할 수 있도록 설계되었습니다.

### GGUF (GPT-Generated Unified Format)
**GGUF**는 `llama.cpp` 라이브러리에 최적화된 포맷입니다. GPU VRAM이 부족한 환경에서도 CPU와 시스템 메모리(RAM)를 혼합하여 사용하는 하이브리드 추론(Hybrid Inference)이 가능합니다. 특히 Apple Silicon(M1/M2/M3 등) 기반의 Mac 환경에서 높은 효율을 보입니다.

## 양자화 모델 구축 및 특수 모델

### Qwen 및 Llama-3 시리즈
Qwen2.5-32B, 72B 및 Qwen3.5-35B 모델을 대상으로 양자화를 수행하였습니다. 해당 모델들은 높은 파라미터 밀도를 보유하고 있어 양자화 시 발생하는 지능 저하가 상대적으로 적게 관찰되었습니다. Llama-3 모델의 경우, 다양한 양자화 포맷 간의 성능 비교를 위한 벤치마크 레퍼런스로 활용됩니다.

### Abliterated 모델
`heretic/abliterated` 시리즈는 모델의 거부 성향(Refusal tendency)을 제어하기 위해 설계되었습니다. 모델이 답변을 회피할 때 발생하는 특정 벡터(Vector)를 수학적으로 제거함으로써, 윤리적/형식적 제약에 의한 답변 거부 현상을 줄이고 보다 직관적인 응답을 생성하도록 구현되었습니다.

## 데이터셋 구축 전략

모델의 성능 고도화를 위해 다음과 같은 두 가지 전략으로 데이터셋을 구축하였습니다.

### Distillation 데이터셋
Claude 3.5 Opus와 같은 고성능 모델을 활용하여 추론 과정(Reasoning Process)을 정교하게 추출한 데이터셋입니다. 한국어와 영어를 포함하여 총 12,000개의 샘플로 구성되었으며, 단계별 사고 과정(Chain-of-Thought, CoT)을 포함하여 모델의 논리적 추론 능력을 학습시키는 데 최적화되어 있습니다.

### SFT(Supervised Fine-Tuning) 데이터셋
모델의 기초 능력 및 기능 수행 능력을 강화하기 위해 대규모 SFT 데이터셋을 구축하였습니다.
- **stage1-reasoning**: 1.3M(130만) 개의 샘플로 구성되었으며, 모델의 기초적인 논리 추론 능력을 확보하는 데 집중합니다.
- **stage2-tools**: 350k(35만) 개의 샘플로 구성되었으며, 외부 도구 호출(Tool Calling) 및 함수 실행 능력을 학습시키는 용도로 사용됩니다.

## 기술적 구현 예시

### 1. ExLlamaV2를 이용한 EXL2 모델 로드
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

# EXL2 설정 로드 및 모델 인스턴스 생성
# 모델 경로: heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw
config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)

# Input: Config object
# Output: Loaded EXL2 model instance
```

### 2. llama.cpp를 이용한 GGUF 모델 실행
```bash
# GGUF 모델을 이용한 CLI 추론 실행
# -m: 모델 파일 경로, -n: 생성 토큰 수
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"

# Input: Prompt string
# Output: Generated text response via CPU/GPU hybrid inference
```

### 3. Transformers를 이용한 GPTQ/AWQ 모델 로드
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

# GPTQ 모델 로드 설정
model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)

# device_map="auto"를 통해 가용 GPU 메모리에 모델 분산 배치
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Input: Tokenized text
# Output: Model prediction
```

## 마무리

본 프로젝트는 로컬 환경에서의 LLM 구동 효율성을 극대화하기 위해 양자화 포맷의 다양성과 데이터셋의 질적 수준을 동시에 확보하는 것을 목표로 하였습니다. 특히 EXL2의 세밀한 bpw 조절 기능과 고성능 모델 기반의 Distillation 데이터셋은 제한된 자원 내에서 모델의 성능을 최대로 끌어올리는 데 기여합니다. 향후에는 더욱 세분화된 비트 설정과 대규모 데이터셋 업데이트를 통해 지속적인 모델 배포를 진행할 예정입니다.
