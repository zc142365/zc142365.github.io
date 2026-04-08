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

요즘 LLM(Large Language Model)을 로컬에서 돌려보는 재미에 푹 빠져 있다. 모델이 커질수록 VRAM 압박이 심해지는데, 이걸 해결하려고 이것저것 만지다 보니 어느새 HuggingFace에 모델 13개랑 데이터셋 8개를 올리게 됐다. 처음엔 그냥 내가 쓰려고 만든 건데, 생각보다 다운로드 수가 올라가는 걸 보니 뿌듯하기도 하고, 내가 정리하면서 배운 것들도 좀 공유해볼까 싶어 글을 써본다.

### 양자화 포맷, 뭘 써야 할까?

모델을 올릴 때 가장 고민했던 게 양자화 포맷이다. 그냥 하나만 올리기엔 각 포맷마다 장단점이 너무 뚜렷해서, 사용자가 상황에 맞게 골라 쓸 수 있도록 여러 버전을 준비했다.

먼저 **GPTQ**는 가장 클래식한 방식이다. 4bit 양자화의 표준 같은 느낌이라 안정성이 높고, `transformers` 라이브러리에서 바로 불러올 수 있어서 접근성이 좋다. **AWQ**는 가중치의 중요도를 고려해서 양자화하기 때문에 GPTQ보다 약간 더 성능(Perplexity)이 잘 나오는 경향이 있다. 그래서 모델의 지능을 최대한 보존하고 싶을 때 선택했다.

하지만 로컬 유저들에게 진짜 중요한 건 **EXL2**와 **GGUF**인 것 같다.

**EXL2**는 `exllamav2`를 사용하는 유저들을 위한 포맷인데, 이게 진짜 물건이다. 가장 큰 장점은 bpw(bits per weight)를 아주 세밀하게 조절할 수 있다는 점이다. 내 VRAM 용량에 맞춰서 "아, 4.5bpw까지는 들어가겠는데?" 싶으면 딱 그만큼만 쓸 수 있다. 이번에 Qwen 시리즈를 양자화할 때 2.55, 4.2, 4.5, 4.7, 5.0bpw 식으로 아주 잘게 쪼개서 올려봤는데, VRAM 한계치에 딱 걸쳐서 최대한의 성능을 뽑아내려는 유저들에게 유용할 것 같다.

**GGUF**는 `llama.cpp` 유저들을 위한 필수 포맷이다. GPU VRAM이 부족해도 CPU랑 RAM을 섞어서(Hybrid) 돌릴 수 있다는 게 최대 강점이다. 맥북(Apple Silicon) 유저나 그래픽 카드가 약한 환경에서는 GGUF가 사실상 유일한 대안이라고 본다.

### 양자화한 모델들: Qwen과 Llama-3

이번 작업의 메인은 **Qwen 시리즈**였다. Qwen2.5-32B랑 72B, 그리고 최근에 나온 Qwen3.5-35B까지 전부 양자화해서 올렸다. Qwen은 모델 자체가 워낙 똑똑해서 양자화를 해도 지능 저하가 생각보다 적게 느껴졌다. 특히 72B 모델을 EXL2로 적절한 bpw를 맞춰서 돌려봤을 때의 그 쾌감은... 직접 해봐야 안다.

**Llama-3** 모델도 빼놓을 수 없다. Llama 시리즈는 워낙 레퍼런스가 많아서 양자화 결과물을 비교하기가 참 좋다.

그리고 좀 특이한 걸 올렸는데, 바로 `heretic/abliterated` 시리즈다. 이건 모델의 '검열(refusal)' 성향을 제거한 모델이다. 가끔 LLM한테 질문하면 "AI로서 답변하기 어렵습니다"라거나 "윤리적인 이유로..."라며 대답을 회피할 때가 있지 않나? 그런 거부 반응을 유발하는 벡터를 수학적으로 제거해서, 좀 더 솔직하고 거침없이 대답하도록 만든 모델이다. 실용적인 관점에서 보면 훨씬 대화가 시원시원하다.

### 데이터셋 구축: Distillation과 SFT

모델만 올린 게 아니라, 학습용 데이터셋도 꽤 공을 들여서 만들었다.

가장 신경 쓴 건 **Distillation 데이터셋**이다. Claude 3.5 Opus(혹은 4.6급 성능) 모델을 활용해서 reasoning(추론) 과정을 아주 정교하게 뽑아냈다. 한글이랑 영어 섞어서 총 12k 샘플을 만들었는데, 모델이 "생각하는 법"을 배울 수 있도록 단계별 사고 과정을 포함시켰다. 이 데이터를 학습시키면 모델의 논리력이 눈에 띄게 좋아지는 걸 확인했다.

그 외에도 대규모 SFT(Supervised Fine-Tuning) 데이터셋을 구축했다.
- `stage1-reasoning`: 1.3M 샘플 규모로, 모델의 기초 추론 능력을 잡는 데 집중했다.
- `stage2-tools`: 350k 샘플로, 모델이 외부 도구(Tool calling)를 얼마나 잘 다루는지 학습시키는 용도다.

### 로컬에서 돌려본 경험과 마무리

사실 이 모든 작업의 시작은 "내 컴퓨터에서 이 큰 모델을 어떻게 하면 쾌적하게 돌릴 수 있을까?"라는 개인적인 갈증이었다. 직접 양자화해서 로컬에서 돌려보니까, EXL2로 bpw를 조절하면서 VRAM 사용량을 모니터링하는 과정이 꽤 재밌다. 딱 내 GPU 메모리에 꽉 차게 모델을 올리고, 텍스트가 쏟아져 나올 때의 그 만족감이 크다.

HuggingFace에 올리고 나서 커뮤니티 반응을 보는데, 다운로드 수가 올라가는 걸 보면 내가 고생해서 만든 데이터셋이나 모델이 누군가에게 도움이 되고 있다는 게 실감 난다. 특히 특정 bpw 설정의 EXL2 모델을 찾는 사람들이 많아서, 앞으로는 더 세밀한 비트 설정으로 모델을 배포해볼 생각이다.

혹시 내가 올린 모델이나 데이터셋을 써본 사람이 있다면, 댓글이나 Issue로 피드백을 남겨주면 좋겠다. 다들 즐거운 로컬 LLM 라이프 즐기길!

---

**참고한 공식 문서 및 사용 예시**

**1. ExLlamaV2 사용 예시 (EXL2 모델 로드)**
```python
from exllamav2 import ExLlamaV2ForCausalLM, ExLlamaV2Config

config = ExLlamaV2Config(model_path="heretic/Qwen2.5-72B-Instruct-EXL2-4.5bpw")
model = ExLlamaV2ForCausalLM.from_pretrained(config)
```

**2. llama.cpp 사용 예시 (GGUF 모델 실행)**
```bash
./main -m heretic/Qwen2.5-32B-Instruct-GGUF/q4_k_m.gguf -n 128 --color -p "Hello, how are you?"
```

**3. Transformers 사용 예시 (GPTQ/AWQ 모델 로드)**
```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "heretic/Llama-3-8B-Instruct-GPTQ"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")
```