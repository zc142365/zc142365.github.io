---
title: "내 HuggingFace 모델과 데이터셋 총정리"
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

# LLM 양자화부터 데이터 증류까지: HuggingFace 모델 및 데이터셋 아카이브

본 기술 블로그에서는 HuggingFace(https://huggingface.co/Jongsim) 계정에 업로드된 다양한 대규모 언어 모델(Large Language Model, LLM)과 데이터셋의 구축 목적, 양자화(Quantization) 전략, 그리고 데이터 증류(Distillation) 프로세스를 기술적으로 정리한다.

## 1. 모델 라인업 및 아키텍처 특성

업로드된 모델은 크게 Llama 3 기반 모델과 Qwen 시리즈로 구분된다. 각 모델은 특정 목적에 최적화된 가중치(Weights)를 보유하고 있다.

### Llama 3 시리즈
`Llama-3-MAAL-8B-Instruct` 모델은 특정 태스크 수행을 위해 미세 조정(Fine-tuning)된 모델이다. 사용자 환경에 따라 선택할 수 있도록 GPTQ(Post-Training Quantization) 및 EXL2(ExLlamaV2) 포맷으로 배포된다. 또한, 고사양 GPU(VRAM 80GB 이상) 환경에서의 테스트를 위해 Llama 3 70B 모델의 EXL2 버전도 포함되어 있다.

### Qwen 3.5 & Heretic 시리즈
가장 높은 활용도를 보이는 `heretic` 시리즈는 Qwen 3.5 MoE(Mixture of Experts) 아키텍처를 기반으로 한다. 

* **Abliteration(거부 성분 제거) 기술**: 모델의 과도한 검열(Censorship)을 완화하기 위해 가중치 공간(Weight Space)에서 거부 반응을 유도하는 특정 성분을 제거하는 기법이 적용되었다. 이를 통해 모델이 "AI로서 답변하기 어렵습니다"와 같은 회피형 답변을 줄이고, 보다 자유롭고 직관적인 답변을 생성하도록 설계되었다.
* **Opus-4.6-Distilled**: Claude 3.5/4.6 Opus 모델의 추론 능력을 이식하기 위해 지식 증류(Knowledge Distillation) 기법을 적용한 모델이다.

## 2. 양자화(Quantization) 포맷별 기술 비교

모델 배포 시 메모리 점유율(Memory Footprint)과 추론 성능(Inference Performance) 사이의 최적점을 찾기 위해 세 가지 주요 포맷을 사용한다.

### GPTQ (Post-Training Quantization)
`transformers` 라이브러리와의 호환성이 가장 높으며, 4비트 단위의 압축에 최적화되어 있다. 구현이 표준화되어 있어 범용적인 사용이 가능하지만, 비트(Bit) 수를 세밀하게 조정하기 어렵다는 특징이 있다.

### GGUF (llama.cpp)
`llama.cpp` 프레임워크에서 사용하는 포맷으로, CPU 추론 및 Apple Silicon(M1/M2/M3) 환경에서 높은 효율을 보인다. 메모리 맵핑(Memory Mapping, mmap) 기술을 통해 VRAM 부족 시 시스템 RAM을 활용하는 능력이 탁월하다.

### EXL2 (ExLlamaV2)
GPU 환경에서 가장 정밀한 제어가 가능한 포맷이다. EXL2의 핵심은 **비트 단위의 세밀한 조절(Fractional Bit-rate Control)**이다.

* **비트 정밀도**: GPTQ가 정수 단위 비트를 사용하는 것과 달리, EXL2는 4.2bpw, 4.5bpw, 4.7bpw와 같이 소수점 단위의 비트(bits per weight, bpw) 설정을 지원한다.
* **VRAM 최적화**: 예를 들어, 사용 가능한 VRAM이 24GB인 환경에서 모델 크기가 25GB일 경우, bpw를 4.7에서 4.5로 미세 조정하여 모델을 VRAM 내에 완전히 적재(All-in-one loading)할 수 있다.

### bpw에 따른 성능 트레이드오프(Trade-off) 분석

| bpw 범위 | 메모리 효율 | 추론 성능(Perplexity) | 권장 용도 |
| :--- | :--- | :--- | :--- |
| **4.0 이하** | 매우 높음 | 급격한 성능 저하 발생 | 저사양 디바이스 테스트용 |
| **4.5 ~ 5.0** | 높음 | 원본(FP16) 대비 미미한 차이 | **최적의 스윗 스팟(Sweet Spot)** |
| **6.0 이상** | 낮음 | 원본과 거의 동일 | 고정밀 연구 및 벤치마크용 |

## 3. 데이터셋 구축: 추론 능력의 증류(Distillation)

모델의 지능은 학습 데이터의 품질에 직결된다. 단순 텍스트 수집이 아닌, 고성능 모델의 사고 과정을 학습시키는 데 집중하였다.

### Claude Opus Reasoning 데이터셋
`claude-opus-4.6-reasoning-12k` 시리즈는 최상위 모델의 **단계별 사고 과정(Chain of Thought, CoT)**을 추출하여 구축되었다.

1. **데이터 추출**: Claude 3.5/4.6 Opus가 복잡한 문제를 해결할 때 생성하는 논리적 흐름을 캡처한다.
2. **언어별 분리**: 영어(`en`)와 한국어(`ko`) 데이터셋을 독립적으로 구성한다.
3. **필터링(Filtering)**: 논리적 비약이 있거나 품질이 낮은 데이터를 제거하는 정제 과정을 거친다.

이 데이터셋을 통해 학습된 모델은 단순한 단어 예측을 넘어, 논리적 인과 관계를 바탕으로 답변을 생성하는 능력을 갖추게 된다.

### SFT(Supervised Fine-Tuning) 단계별 구성
모델의 에이전트(Agent) 기능을 강화하기 위해 단계별 SFT 데이터셋을 구축한다.

* **Stage 1 (Reasoning)**: 논리적 추론 및 문제 해결 능력 강화.
* **Stage 2 (Tools)**: 함수 호출(Function Calling) 및 외부 도구 활용 능력 학습.

## 4. 실전 활용 가이드 (Quick Start)

### EXL2 모델 추론 (ExLlamaV2)
EXL2 모델은 `exllamav2` 라이브러리를 사용하여 로드한다.

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# 모델 경로 및 설정 로드
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# 추론 프로세스 수행
# 상세 구현은 공식 문서(https://github.com/turboderp/exllamav2) 참조
```

### GGUF 모델 실행 (llama.cpp)
터미널 환경에서 `llama.cpp`를 통해 즉시 실행 가능하다.

```bash
# GGUF 모델 실행 예시
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Explain the concept of quantum entanglement." \
       -n 512 --color
```

**입출력 예시:**
* **Input**: `Explain the concept of quantum entanglement.`
* **Output**: (모델의 논리적 설명 출력)

### 데이터셋 로드 (HuggingFace Datasets)
구축된 데이터셋은 `datasets` 라이브러리를 통해 즉시 학습에 활용할 수 있다.

```python
from datasets import load_dataset

# 한국어 추론 데이터셋 로드
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")

# 데이터 샘플 확인
print(f"Instruction: {dataset['train'][0]['instruction']}")
print(f"Response: {dataset['train'][0]['response']}")
```

**출력 예시:**
```text
Instruction: [수학 문제 또는 논리 퀴즈]
Response: [단계별 사고 과정(CoT)이 포함된 정답]
```

## 5. 결론

LLM 기술의 발전 속도에 대응하기 위해 양자화 효율화와 고품질 데이터셋 구축은 필수적이다. 본 저장소의 모델과 데이터셋은 로컬 환경에서의 LLM 활용도를 극대화하고, 고성능 모델의 추론 능력을 효율적으로 배포하는 것을 목표로 한다. 지속적인 업데이트를 통해 최적화된 모델 아키텍처를 공유할 예정이다.
