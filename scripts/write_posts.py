#!/usr/bin/env python3
"""Generate technical blog posts using local LLM (Gemma-4-26B)."""

import json
import os
import time
import requests
from datetime import datetime

API_URL = os.getenv("LLM_API_URL", "http://localhost:8080/v1/chat/completions")
MODEL = os.getenv("LLM_MODEL", "gemma-4-26b")
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "ko", "post")

POSTS = [
    {
        "slug": "mcp-agent-ecosystem",
        "title": "MCP로 AI 에이전트 생태계 구축하기",
        "tags": ["MCP", "AI", "Agent", "Python", "FastAPI"],
        "categories": ["AI/ML"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘. AI가 쓴 것 같은 딱딱한 문체는 피해줘.

주제: MCP(Model Context Protocol)를 활용한 AI 에이전트 생태계 구축

내용에 포함할 것:
- MCP가 뭔지, 왜 필요한지 (Anthropic이 만든 표준 프로토콜)
- 하나의 AI 에이전트에 여러 MCP 서버를 연결해서 117개 이상의 도구를 통합한 경험
- ScaleMCP: RAG 기반으로 도구를 자동 선택하는 방식 (semantic 70% + keyword 30% 하이브리드)
- Git, Docker, 파일시스템, 브라우저, Shell 등 17개 MCP 서버를 운영한 실제 경험
- LiteLLM을 통해 여러 LLM 백엔드(OpenAI, Ollama, llama.cpp 등)를 교체 가능하게 만든 방법
- mem0 + ChromaDB를 이용한 장기 기억 시스템
- FastAPI로 OpenAI 호환 API 서버 구현

코드 예시는 내 실제 코드 대신 인터넷에서 참고할 수 있는 공식 문서나 레퍼런스 코드를 사용해줘.
예를 들어 MCP 서버 연결 예시는 Anthropic 공식 문서의 코드를, LiteLLM은 공식 docs의 예시를 활용해.

분량: 2000-3000자 정도
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
    {
        "slug": "local-llm-hosting",
        "title": "로컬 LLM 호스팅: llama.cpp로 나만의 AI 서버 구축하기",
        "tags": ["LLM", "llama.cpp", "Gemma", "GGUF", "AI"],
        "categories": ["AI/ML"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘.

주제: llama.cpp와 Gemma-4로 로컬 LLM 서버 구축하기

내용에 포함할 것:
- 왜 로컬 LLM을 돌리려고 했는지 (비용, 프라이버시, 오프라인 등)
- llama.cpp의 llama-server를 사용해서 OpenAI 호환 API를 로컬에서 띄운 경험
- GGUF 포맷이 뭔지, 양자화(Q4, Q8 등)에 따른 성능/메모리 트레이드오프
- Gemma-4-26B 모델을 로컬에서 돌린 경험 (VRAM 요구사항, 속도 등)
- Unsloth를 활용한 모델 파인튜닝 경험 (2-5배 빠른 학습, 70% 적은 VRAM)
- 실제 다른 서비스(블로그 번역, 코드 리뷰 등)에 로컬 LLM을 연동해서 사용한 사례

코드 예시는 llama.cpp 공식 GitHub과 Unsloth 공식 문서의 레퍼런스 코드를 사용해줘.

분량: 2000-3000자
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
    {
        "slug": "hugo-multilingual-blog",
        "title": "Hugo로 8개 언어 다국어 블로그 구축하기",
        "tags": ["Hugo", "i18n", "Blog", "Go", "Multilingual"],
        "categories": ["Web"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘.

주제: Hugo 정적 사이트 생성기로 8개 언어 다국어 블로그 만들기

내용에 포함할 것:
- Hugo의 다국어 지원 기능 (contentDir 방식 vs 파일명 방식)
- 8개 언어(한국어, 영어, 일본어, 중국어, 프랑스어, 스페인어, 러시아어, 아랍어) 설정 경험
- i18n 파일로 UI 문자열 번역하는 방법
- 로컬 LLM을 활용한 자동 번역 파이프라인 구축 (Python 스크립트)
- 언어별 콘텐츠 디렉토리 구조
- 아랍어 RTL 레이아웃 지원
- GitHub Pages에 배포하면서 겪은 언어 코드 이슈 (zh vs zh-cn 등)
- utterances를 이용한 다국어 댓글 시스템

코드 예시는 Hugo 공식 문서의 다국어 설정 예시를 사용해줘.

분량: 2000-3000자
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
    {
        "slug": "unity-ai-game-dev",
        "title": "Unity와 AI를 결합한 3D 액션 RPG 개발기",
        "tags": ["Unity", "C#", "GameDev", "AI", "MCP"],
        "categories": ["GameDev"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘.

주제: Unity 2022 LTS와 AI(MCP)를 활용한 3D 액션 RPG 게임 개발

내용에 포함할 것:
- Unity 2022.3 LTS로 원신 스타일 3D 액션 RPG(ElementalHunters)를 만든 경험
- 절차적 던전 생성(Procedural Generation)과 NavMesh AI 구현
- Cinemachine 카메라 시스템으로 3인칭 카메라 구현
- 원소 전투 시스템과 파티클 이펙트
- Unity-MCP를 사용해서 AI가 Unity 에디터를 조작하는 워크플로우 (50개 도구)
- AI와 함께 게임 개발하면서 느낀 점 (장단점)
- VRM 캐릭터를 Unity에 가져와서 사용한 경험

코드 예시는 Unity 공식 문서와 튜토리얼의 레퍼런스 코드를 사용해줘.

분량: 2000-3000자
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
    {
        "slug": "vrm-vtuber-tech-stack",
        "title": "VRM과 VTuber 기술 스택: 웹에서 3D 아바타 구현하기",
        "tags": ["VRM", "VTuber", "Three.js", "Babylon.js", "WebGL"],
        "categories": ["Web", "3D"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘.

주제: 웹 기반 VRM 아바타와 VTuber 기술 스택 구축

내용에 포함할 것:
- VRM 포맷이 뭔지 (Pixiv가 만든 3D 아바타 표준)
- Three.js로 웹에서 VRM 모델을 로드하고 렌더링한 경험
- Babylon.js를 사용한 또 다른 VRM 뷰어 구현
- VRMA 애니메이션 포맷과 11개 프리셋 애니메이션 구현
- Open-LLM-VTuber 프로젝트: AI + TTS + VRM을 결합한 가상 캐릭터
- Electron으로 데스크톱 앱으로 패키징한 경험
- Live2D vs VRM 비교

코드 예시는 @pixiv/three-vrm 공식 문서와 Three.js 공식 예제를 사용해줘.

분량: 2000-3000자
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
    {
        "slug": "electron-desktop-apps",
        "title": "Electron으로 크로스플랫폼 데스크톱 앱 만들기",
        "tags": ["Electron", "TypeScript", "React", "Desktop", "Vite"],
        "categories": ["Desktop"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘.

주제: Electron + Vite + React로 크로스플랫폼 데스크톱 앱 개발

내용에 포함할 것:
- Electron-Vite 조합으로 빠른 개발 환경 구축한 경험
- React + TypeScript로 데스크톱 UI 구현
- Chakra UI로 반응형 디자인 적용
- bolt.diy: 브라우저 기반 AI 코딩 IDE를 Electron으로 감싼 경험
- Open-LLM-VTuber: AI VTuber를 데스크톱 앱으로 만든 경험
- IPC 통신과 메인/렌더러 프로세스 구조
- Windows, macOS, Linux 크로스 빌드 설정
- 19개 이상의 LLM 프로바이더를 앱 안에서 교체 가능하게 구현한 방법

코드 예시는 electron-vite 공식 문서와 Electron 공식 가이드의 레퍼런스 코드를 사용해줘.

분량: 2000-3000자
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
    {
        "slug": "web-crawling-security",
        "title": "웹 크롤링부터 보안 자동화까지",
        "tags": ["Crawler", "Playwright", "Security", "Python", "Tor"],
        "categories": ["Security"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘.

주제: Python 웹 크롤링과 보안 테스트 자동화

내용에 포함할 것:
- 다양한 크롤러를 만든 경험 (상품 정보, URL, Tor 네트워크 등)
- Playwright를 사용한 브라우저 자동화와 보안 테스트
- Tor 네트워크를 경유한 익명 크롤링 구현
- VulnHunter: MCP 기반 보안 취약점 스캐너 (70개 이상의 보안 도구)
- AI를 활용한 보안 분석 자동화
- 크롤링할 때 주의할 점 (robots.txt, rate limiting, 법적 고려사항)
- Flet UI 프레임워크로 크롤러 GUI 만든 경험

코드 예시는 Playwright 공식 문서와 Python requests/BeautifulSoup 레퍼런스를 사용해줘.

분량: 2000-3000자
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
    {
        "slug": "react-native-mobile-dev",
        "title": "React Native와 Expo로 모바일 앱 개발하기",
        "tags": ["ReactNative", "Expo", "Mobile", "TypeScript", "CrossPlatform"],
        "categories": ["Mobile"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 반드시 한국어로 작성하고, 사람이 직접 경험하며 쓴 것처럼 자연스럽게 작성해줘.

주제: React Native와 Expo로 크로스플랫폼 모바일 앱 개발

내용에 포함할 것:
- Expo를 선택한 이유 (vs 순수 React Native, Flutter)
- iOS와 Android를 한 코드베이스로 개발한 경험
- TypeScript로 타입 안전한 모바일 앱 개발
- AI VTuber 앱을 모바일로 포팅하면서 겪은 이슈 (WebSocket, 오디오 등)
- Expo Router로 네비게이션 구현
- 네이티브 모듈과 Expo SDK의 균형
- 실제 빌드/배포 과정 (EAS Build)

코드 예시는 Expo 공식 문서와 React Native 공식 가이드의 레퍼런스 코드를 사용해줘.

분량: 2000-3000자
마크다운 형식으로 작성하되 frontmatter는 제외해줘."""
    },
]


def generate_post(post_info: dict) -> str:
    """Call local LLM to generate a blog post."""
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "너는 개발 블로그 글을 작성하는 한국인 개발자야. "
                    "자연스럽고 편안한 문체로 써. '~했다', '~인 것 같다', '~해봤는데' 같은 표현을 써. "
                    "절대 '~입니다', '~합니다' 같은 존댓말은 쓰지 마. "
                    "'첫째, 둘째' 같은 나열식 표현도 피해. "
                    "실제 경험을 공유하는 느낌으로 써줘. "
                    "코드 예시를 넣을 때는 반드시 인터넷에서 찾을 수 있는 공식 문서나 "
                    "레퍼런스 코드를 사용해. 개인 코드는 절대 넣지 마."
                ),
            },
            {"role": "user", "content": post_info["prompt"]},
        ],
        "temperature": 0.7,
        "max_tokens": 4096,
    }
    resp = requests.post(API_URL, json=payload, timeout=300)
    resp.raise_for_status()
    data = resp.json()
    content = data["choices"][0]["message"]["content"]
    # Strip markdown code fences if wrapped
    if content.startswith("```"):
        lines = content.split("\n")
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        content = "\n".join(lines)
    return content


def create_frontmatter(post_info: dict) -> str:
    """Create Hugo frontmatter."""
    now = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+09:00")
    tags = "\n".join(f"  - {t}" for t in post_info["tags"])
    cats = "\n".join(f"  - {c}" for c in post_info["categories"])
    return f"""---
title: "{post_info['title']}"
date: {now}
draft: false
tags:
{tags}
categories:
{cats}
---

"""


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for i, post in enumerate(POSTS):
        filename = f"{datetime.now().strftime('%Y-%m-%d')}-{post['slug']}.md"
        filepath = os.path.join(OUTPUT_DIR, filename)
        if os.path.exists(filepath):
            print(f"[{i+1}/{len(POSTS)}] SKIP (exists): {filename}")
            continue
        print(f"[{i+1}/{len(POSTS)}] Generating: {post['title']}...")
        start = time.time()
        try:
            body = generate_post(post)
            frontmatter = create_frontmatter(post)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(frontmatter + body)
            elapsed = time.time() - start
            print(f"  -> Done ({elapsed:.0f}s, {len(body)} chars)")
        except Exception as e:
            print(f"  -> ERROR: {e}")
    print("\nAll posts generated!")


if __name__ == "__main__":
    main()
