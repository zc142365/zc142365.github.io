---
title: "내 GitHub 프로젝트 총정리: 오픈소스 포트폴리오"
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

# GitHub 프로젝트 아카이브: 기술적 도전과 문제 해결의 기록

GitHub 저장소는 단순한 코드의 저장소를 넘어, 특정 기술적 문제를 정의하고 이를 해결하기 위해 수행한 엔지니어링 과정의 기록물이다. 본 포스팅에서는 LLM(Large Language Model) 최적화, 인프라 자동화, 그리고 시스템 유틸리티 개발을 중심으로 진행한 주요 프로젝트들의 기술적 아키텍처와 구현 상세를 정리한다.

## 1. AI 및 LLM: 모델 최적화와 라이브러리 커스텀

최근 프로젝트의 핵심은 LLM의 로컬 환경 구동 및 추론 효율성 극대화에 집중되어 있다. 단순히 API를 호출하는 수준을 넘어, 모델의 가중치를 직접 제어하고 라이브러리의 내부 로직을 수정하는 과정을 포함한다.

### Local-LLM-Finetune-Journey: 모델 양자화 및 파인튜닝
이 프로젝트는 제한된 하드웨어 자원 내에서 고성능 코딩 모델을 구동하기 위한 최적화 파이프라인을 구축하는 것을 목표로 한다.

*   **Base Model**: Qwen2.5 32B Coder
*   **Optimization Process**:
    1.  **Llamafied**: 모델 아키텍처를 Llama 구조와 호환되도록 변환.
    2.  **QDora (Orpo, Hermes)**: 데이터셋 기반의 파인튜닝(Fine-tuning)을 통해 특정 도메인 성능 향상.
    3.  **Quantization**: GPTQ(Generalized Post-Training Quantization) 알고리즘을 적용하여 INT4 정밀도로 양자화 수행.
*   **결과**: 모델의 파라미터 크기를 줄여 VRAM(Video RAM) 점유율을 낮추면서도, 추론 성능(Perplexity)의 손실을 최소화하는 최적의 균형점을 도출하였다.

### qwen-image-diffusers-patch: 오픈소스 라이브러리 패치
`diffusers` 라이브러리 사용 중 발생하는 경로 참조 오류 및 로딩 로직의 병목 현상을 해결하기 위한 프로젝트이다.

*   **문제 정의**: 특정 환경에서 `pipeline_loading_utils.py` 내의 파일 로딩 로직이 예외를 발생시키거나 비효율적인 I/O를 유발함.
*   **해결 방법**: 라이브러리의 소스 코드를 직접 분석하여 로직을 수정하는 패치(Patch)를 적용하였다.
*   **의의**: 외부 라이브러리를 블랙박스로 간주하지 않고, 내부 구현(Implementation)을 직접 수정하여 런타임 오류를 해결하는 엔지니어링 접근 방식을 채택하였다.

### yolo-ollama-flet-gui: AI 모델 제어 인터페이스
CLI(Command Line Interface) 환경의 높은 진입장벽을 해소하기 위해 Python 기반의 GUI(Graphical User Interface)를 구현하였다.

*   **Stack**: Python, Flet (Flutter-based framework)
*   **Core Logic**: YOLO(You Only Look Once) 객체 탐지 모델과 Ollama LLM 엔진을 백엔드에서 제어하며, 사용자의 입력에 따라 모델 실행 및 결과 출력을 시각화한다.
*   **목표**: 기술적 복잡도를 추상화하여 사용자 경험(UX)을 개선하는 데 중점을 두었다.

## 2. Infrastructure & DevOps: IaC 및 관리 자동화

인프라 관리의 핵심은 휴먼 에러(Human Error)를 방지하고, 모든 설정을 코드로 관리하여 재현성을 확보하는 것이다.

### portainer-fork: UI 커스터마이징을 통한 워크플로우 최적화
Docker 및 Kubernetes 관리 도구인 Portainer의 기능을 확장하기 위한 포크(Fork) 프로젝트이다.

*   **기술 스택**: TypeScript, Go
*   **구현 목적**: 기존 UI의 오버헤드를 줄이고, 특정 운영 환경에 최적화된 대시보드 및 워크플로우를 구현하기 위해 직접 소스 코드를 수정하였다.
*   **학습 효과**: 오픈소스 프로젝트의 아키텍처를 분석하고, 대규모 코드베이스에 기여(Contribution)할 수 있는 역량을 확보하였다.

### IaC 및 컨테이너 최적화 (CF_Service_Infra & CM_ott_Dockerfile)
인프라 구축의 자동화와 배포 효율성을 높이기 위한 프로젝트이다.

*   **AWS CloudFormation**: 프라이빗 클라우드 인프라를 선언적(Declarative)으로 정의하여 구축함으로써 인프라의 일관성을 유지하였다.
*   **Dockerfile Optimization**: Spring Boot 애플리케이션 배포를 위한 Dockerfile을 작성할 때, 멀티 스테이지 빌드(Multi-stage Build)를 적용하여 최종 이미지 크기를 경량화하고 보안성을 강화하였다.

### Easy-GPU-PV-KoreanGuide: 시스템 설정 자동화
Windows Hyper-V 환경에서 GPU Paravirtualization(GPU-PV)을 설정하는 복잡한 과정을 자동화하였다.

*   **구현 방식**: PowerShell 스크립트를 작성하여 복잡한 레지스트리 및 설정 과정을 단일 명령어로 수행할 수 있도록 구현하였다.
*   **가치**: 기술 문서의 접근성을 높이고, 설정 과정에서의 수동 작업을 최소화하여 환경 구축 시간을 단축하였다.

## 3. Automation & Utilities: 반복 작업의 코드화

개발 및 운영 과정에서 발생하는 반복적인 태스크를 자동화하여 생산성을 높이는 데 주력하였다.

| 프로젝트명 | 기술 스택 | 주요 기능 및 구현 내용 |
| :--- | :--- | :--- |
| `product_url_crawler` | Python, Selenium | 웹 브라우저 자동화를 통한 URL 데이터 수집 및 추출 |
| `keyboard_mouse_listener` | Python, pynput | OS 레벨의 입력 이벤트를 감지하는 시스템 리스너 구현 |
| `SimpleVirtualBackground` | Python, Electron, UnityCaptureFilter | 가상 웹캠 프레임을 캡처하여 실시간 영상 배경을 처리하는 데스크톱 앱 |

## 결론: 지속 가능한 엔지니어링을 위한 기록

GitHub 저장소 운영은 단순히 코드를 업로드하는 행위를 넘어, 다음 세 가지 관점에서의 전략적 활동을 포함한다.

1.  **Documentation (문서화)**: 과거의 의사결정 근거를 기록하여 기술적 부채를 방지하고 유지보수성을 높인다.
2.  **Contribution (기여)**: 해결된 문제를 오픈소스로 공유함으로써 커뮤니티의 문제 해결 비용을 낮춘다.
3.  **Growth (성장)**: 코드의 공개를 통해 코드 퀄리티를 강제하고, 체계적인 README 작성을 통해 기술 커뮤니케이션 능력을 배양한다.

본 아카이브는 향후 진행될 기술적 도전의 토대가 되며, 지속적인 업데이트를 통해 확장될 예정이다.
