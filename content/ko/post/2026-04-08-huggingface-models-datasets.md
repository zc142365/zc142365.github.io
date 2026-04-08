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

# LLM 양자화부터 데이터 증류까지: 내가 HuggingFace에 모델과 데이터셋을 올리는 이유

최근 LLM(Large Language Model)을 로컬 환경에서 돌려보거나, 특정 목적에 맞게 튜닝하는 작업에 푹 빠져있다. 단순히 남이 만든 모델을 가져다 쓰는 걸 넘어, 직접 데이터를 정제하고 양자화해서 공유해보니 생각보다 배울 게 정말 많았다. 

내 HuggingFace 계정([Jongsim](https://huggingface.co/Jongsim))에 하나둘씩 쌓여가는 모델과 데이터셋들을 정리하면서, 내가 어떤 고민을 하며 작업했는지 기록을 남겨보려고 한다.

---

## 1. 어떤 모델들을 만들었나?

내가 올린 모델들을 쭉 보면 크게 두 가지 줄기로 나뉜다. 하나는 Llama 3 기반이고, 다른 하나는 최근 가장 핫한 Qwen 시리즈다.

### Llama 3 시리즈
Llama 3 기반으로는 `Llama-3-MAAL-8B-Instruct` 모델이 있다. 이건 특정 목적을 위해 튜닝된 버전인데, EXL2 포맷과 GPTQ 포맷 두 가지로 배포했다. Llama 3 70B 모델도 EXL2로 양자화해서 올려두었는데, 이건 고사양 GPU를 가진 유저들이 테스트해볼 수 있게 의도했다.

### Qwen 3.5 & Heretic 시리즈 (Main Focus)
사실 내 계정에서 가장 반응이 뜨거운 건 Qwen 3.5 기반의 `heretic` 시리즈다. `Qwen3.5-35B-A3B-heretic` 모델은 Qwen 3.5 MoE(Mixture of Experts) 모델을 베이스로 한다. 

여기서 'heretic'이나 'abliterated'라는 이름이 붙은 이유는 모델의 '검열(Censorship)'을 완화했기 때문이다. 요즘 모델들은 너무 안전함만 추구하다 보니 답변이 지나치게 교과서적이거나, 특정 질문에 "AI로서 답변하기 어렵습니다"라며 회피하는 경우가 많다. 이를 해결하기 위해 모델의 가중치에서 특정 거부 반응을 유도하는 성분을 제거(abliteration)하거나, 더 자유로운 답변을 하도록 튜닝한 모델들이 바로 이 시리즈다.

특히 `Opus-4.6-Distilled` 버전은 Claude 3.5/4.6 Opus 급의 추론 능력을 이식하려고 노력한 결과물이다.

---

## 2. 양자화(Quantization)의 세계: EXL2, GGUF, GPTQ

모델을 만들 때 가장 고민되는 게 바로 '어떤 포맷으로 배포할 것인가'다. 성능과 메모리 사이의 줄타기가 핵심이다.

### GPTQ (Post-Training Quantization)
`Llama-3-MAAL-8B-Instruct-v0.1-GPTQ`처럼 사용하는 방식이다. 4비트 정도로 모델을 압축할 때 가장 대중적이다. 구현이 쉽고 `transformers` 라이브러리와 궁합이 아주 좋다. 하지만 비트 수를 아주 세밀하게 조절하기는 어렵다는 단점이 있다.

### GGUF (llama.cpp)
`Qwen3.5-35B-A3B-heretic-GGUF` 모델들이 여기에 해당한다. `llama.cpp` 프로젝트에서 사용하는 포맷인데, CPU나 Apple Silicon(M1/M2/M3) 환경에서 LLM을 돌릴 때 독보적이다. 메모리 효율이 엄청나고, VRAM이 부족할 때 시스템 RAM을 끌어다 쓰는 능력이 탁월하다.

### EXL2 (ExLlamaV2)
내가 가장 애정하는 포맷이다. `Qwen2.5-32B-AGI-4.5bpw-exl2` 같은 모델들이 이 포맷이다. EXL2의 최대 장점은 **'비트 단위의 세밀한 조절'**이 가능하다는 것이다. 

GPTQ는 보통 4비트 단위로 딱딱 끊기지만, EXL2는 4.2bpw, 4.5bpw, 4.7bpw처럼 소수점 단위로 비트 수를 정할 수 있다. 내 GPU VRAM이 24GB인데 모델이 25GB라면, 4.7bpw로 살짝 깎아서 딱 맞게 올인원(All-in-one) 세팅을 할 수 있다는 뜻이다.

### bpw(bits per weight)와 성능 트레이드오프
작업을 하면서 느낀 건데, bpw가 낮아질수록 메모리 점유율은 드라마틱하게 줄어들지만, 지능(Perplexity)도 같이 떨어진다. 

- **4.0bpw 이하**: 모델이 가벼워지긴 하지만, 복잡한 논리 추론에서 '멍청해지는' 게 눈에 보인다.
- **4.5bpw ~ 5.0bpw**: 내가 가장 추천하는 스윗 스팟(Sweet Spot)이다. 원본 모델과 비교해도 체감 성능 차이가 거의 없으면서 메모리는 절반 가까이 아낄 수 있다.
- **6.0bpw 이상**: 거의 원본(FP16)에 근접하지만, 굳이 이 정도까지 써야 하나 싶은 생각이 들 때가 있다.

---

## 3. 데이터셋: Claude의 지능을 증류(Distillation)하다

모델만큼 공을 들인 게 데이터셋이다. 단순히 인터넷 데이터를 긁어온 게 아니라, 고성능 모델의 '사고 과정'을 학습시키는 데 집중했다.

### Claude Opus Reasoning 데이터셋
`claude-opus-4.6-reasoning-12k` 시리즈는 내가 가장 공들인 작업이다. Claude 3.5/4.6 Opus 같은 최상급 모델이 문제를 풀 때 보여주는 '단계별 사고 과정(Chain of Thought)'을 추출해서 정리했다. 

단순히 정답만 있는 게 아니라, "왜 이런 결론에 도달했는지"에 대한 논리적 흐름이 포함되어 있다. 이걸 영어(`en`) 버전과 한국어(`ko`) 버전으로 나누고, 품질을 높이기 위해 필터링(`filtered`) 작업까지 거쳤다. 

이 데이터셋을 통해 모델을 학습시키면, 모델이 단순히 다음 단어를 예측하는 게 아니라 '생각하며 말하는 법'을 배우게 된다. 이게 바로 `heretic-Opus-4.6-Distilled` 모델이 높은 다운로드 수를 기록한 비결이라고 생각한다.

### SFT(Supervised Fine-Tuning) 데이터셋
`sft-stage1-reasoning`과 `sft-stage2-tools` 데이터셋은 모델의 기본기를 다지는 용도다. 
- **Stage 1**: 논리적 추론 능력을 강화한다.
- **Stage 2**: 모델이 외부 도구(Tool/Function Calling)를 사용하는 법을 익히게 한다.

이런 단계별 데이터셋을 구축해야 모델이 단순 챗봇을 넘어 '에이전트'로서 동작할 수 있다.

---

## 4. 커뮤니티의 반응과 공유의 의미

결과적으로 `Qwen3.5-35B-A3B-heretic-GGUF` 모델은 다운로드 수가 800회를 넘겼고, 여러 모델이 수백 회 이상의 다운로드를 기록하고 있다. 특히 `abliterated` 모델들에 대해 "답변이 훨씬 시원시원하다"거나 "검열 때문에 답답했는데 이건 다르다"라는 피드백을 받을 때 정말 뿌듯하다.

내가 이런 모델과 데이터셋을 만드는 이유는 명확하다. 
1. **로컬 LLM의 한계 돌파**: 고가의 클라우드 API 없이도 내 컴퓨터에서 최고 수준의 성능을 내고 싶었다.
2. **데이터의 가치 증명**: 좋은 모델은 결국 좋은 데이터에서 나온다는 걸 직접 보여주고 싶었다.
3. **오픈소스 기여**: 내가 고생해서 만든 최적화 포맷(EXL2 등)이 다른 개발자들에게 실질적인 도움이 되길 바랐다.

---

## 5. 실전 활용 팁 (Quick Start)

내가 만든 모델들을 사용해보고 싶은 사람들을 위해 간단한 가이드를 적어둔다.

### EXL2 모델 사용하기 (ExLlamaV2)
EXL2 모델은 `exllamav2` 라이브러리를 써야 제 성능이 나온다.

```python
from exllamav2 import ExLlamaV2, ExLlamaV2Config, ExLlamaV2Cache

# 모델 설정
config = ExLlamaV2Config(model_path="Jongsim/Qwen2.5-32B-AGI-4.5bpw-exl2")
model = ExLlamaV2(config)
cache = ExLlamaV2Cache(model)

# 추론 루프는 공식 문서를 참고하는 게 가장 정확하다
# https://github.com/turboderp/exllamav2
```

### GGUF 모델 사용하기 (llama.cpp)
GGUF는 터미널에서 바로 실행해볼 수 있어 간편하다.

```bash
# llama.cpp 빌드 후 실행 예시
./main -m Jongsim/Qwen3.5-35B-A3B-heretic-GGUF/ggml-model-Q4_K_M.gguf \
       -p "Why is the sky blue?" \
       -n 512 --color
```

### Transformers로 데이터셋 로드하기
내가 만든 데이터셋을 학습에 써보고 싶다면 이렇게 하면 된다.

```python
from datasets import load_dataset

# 한국어 추론 데이터셋 로드
dataset = load_dataset("Jongsim/claude-opus-4.6-reasoning-12k-ko-filtered-v2")
print(dataset['train'][0]['instruction'])
```

---

## 마치며

LLM 분야는 정말 빠르게 변한다. 어제의 최신 모델이 오늘의 구형 모델이 되기도 한다. 하지만 모델을 양자화하고, 데이터를 정제하며 얻은 '감각'은 변하지 않는 것 같다. 

앞으로도 더 정교한 데이터셋과, 더 효율적인 양자화 모델로 내 HuggingFace 페이지를 채워나갈 생각이다. 혹시 사용해보고 불편한 점이나 아이디어가 있다면 언제든 피드백을 부탁한다. 즐거운 로컬 LLM 생활 되길!