---
title: "MCP로 AI 에이전트 생태계 구축하기"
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

## 개요

AI 에이전트(AI Agent)의 성능은 단순히 언어 모델(LLM)의 추론 능력에만 의존하지 않는다. 에이전트가 외부 환경과 상호작용하며 실질적인 과업을 수행하기 위해서는 파일 시스템 접근, 코드 실행, 웹 브라우징 등 다양한 도구(Tool)와의 연동이 필수적이다. 기존 방식은 각 서비스마다 개별적인 API 인터페이스를 설계하고 에이전트에 연결해야 하는 번거로움이 있었으나, Anthropic에서 발표한 MCP(Model Context Protocol)를 통해 이러한 문제를 표준화된 방식으로 해결할 수 있게 되었다.

MCP는 AI 모델과 외부 데이터 소스, 도구 간의 통신 규격을 통일하는 표준 프로토콜이다. 이는 하드웨어의 USB(Universal Serial Bus) 포트와 유사한 역할을 수행하며, 규격에 맞춘 서버만 연결하면 즉시 에이전트의 기능을 확장할 수 있는 환경을 제공한다.

## 아키텍처 및 확장성

본 프로젝트에서는 MCP를 기반으로 Git, Docker, File System, Browser, Shell 등 다양한 MCP 서버를 통합하여 에이전트 생태계를 구축하였다. 구축 결과, 총 17개의 MCP 서버를 운영하며 에이전트가 활용 가능한 도구의 수를 117개 이상으로 확장하는 데 성공하였다.

도구의 수가 급격히 증가함에 따라 발생하는 '컨텍스트 윈도우(Context Window) 포화' 및 '도구 선택 오류(Tool Selection Error)' 문제를 해결하기 위해 다음과 같은 계층적 구조를 설계하였다.

1.  **Protocol Layer**: MCP를 통한 도구 및 데이터 소스 표준 연결
2.  **Retrieval Layer (ScaleMCP)**: 하이브리드 검색 기반의 동적 도구 선택
3.  **Abstraction Layer (LiteLLM)**: 모델 공급자(Provider) 독립적 인터페이스 제공
4.  **Memory Layer (mem0 & ChromaDB)**: 사용자 맥락 유지를 위한 장기 기억 저장소
5.  **Service Layer (FastAPI)**: OpenAI 호환 API 서버 제공

## 핵심 구현

### 1. ScaleMCP: 하이브리드 검색 기반 도구 선택

도구의 수가 방대해지면 모든 도구의 명세(Specification)를 프롬프트에 포함하는 것이 불가능해진다. 이를 해결하기 위해 RAG(Retrieval-Augmented Generation) 개념을 도구 선택 과정에 도입한 ScaleMCP를 구현하였다. 

단순한 시맨틱 검색(Semantic Search)은 의미론적 유사도에만 의존하여 특정 키워드가 포함된 도구를 놓치는 경우가 발생한다. 이를 보완하기 위해 시맨틱 검색 70%와 키워드 검색(Keyword Search) 30%를 결합한 하이브리드 검색(Hybrid Search) 방식을 적용하였다. 이를 통해 도구의 수가 증가하더라도 검색 정확도를 안정적으로 유지할 수 있었다.

### 2. LiteLLM을 이용한 모델 추상화

특정 모델에 대한 종속성(Dependency)을 탈피하기 위해 LiteLLM을 사용하여 백엔드를 추상화하였다. 이를 통해 코드 수정 없이 OpenAI, Ollama, llama.cpp 등 다양한 모델 엔진을 교체할 수 있는 유연성을 확보하였다.

```python
from litellm import completion

# 모델 명칭 변경만으로 OpenAI에서 로컬 Ollama 환경으로 즉시 전환 가능
# input: {"content": "안녕?", "role": "user"}
# output: LLM의 응답 객체 (OpenAI 규격 준수)
response = completion(
    model="ollama/llama3", 
    messages=[{"content": "안녕?", "role": "user"}]
)
```

### 3. 장기 기억 시스템 (Long-term Memory)

에이전트의 연속성을 보장하기 위해 mem0와 ChromaDB를 조합한 기억 시스템을 구축하였다. 사용자의 대화 맥락과 특징적인 정보를 추출하여 벡터 데이터베이스(Vector Database)인 ChromaDB에 저장하고, 질의 시 관련 맥락을 재구성하여 프롬프트에 주입하는 방식이다. 이를 통해 과거의 작업 이력이나 사용자 선호도를 반영한 개인화된 응답이 가능하다.

## 성능 및 결과

구축된 시스템은 FastAPI를 기반으로 OpenAI 호환 API 서버 형태로 배포되었다. OpenAI API 규격을 준수함으로써 기존의 다양한 LLM 라이브러리와 프레임워크를 수정 없이 즉시 통합할 수 있는 호환성을 확보하였다.

| 구분 | 적용 기술 | 주요 역할 |
| :--- | :--- | :--- |
| **Protocol** | MCP | 도구 및 데이터 연결 표준화 |
| **Search** | Hybrid (Semantic 70% + Keyword 30%) | 도구 선택 정확도 최적화 |
| **Model Interface** | LiteLLM | 모델 교체 유연성 확보 |
| **Memory** | mem0 + ChromaDB | 사용자 맥락 및 장기 기억 저장 |
| **Serving** | FastAPI | OpenAI 호환 API 제공 |

## 마무리

AI 에이전트 생태계 구축의 핵심은 모델의 성능을 넘어 도구(Tool), 기억(Memory), 그리고 모델 간의 유연한 전환(Model Agnostic)을 어떻게 설계하느냐에 달려 있다. MCP라는 표준 프로토콜의 등장은 에이전트가 외부 세계와 상호작용하는 방식을 더욱 체계적이고 확장 가능하게 변화시키고 있다.
