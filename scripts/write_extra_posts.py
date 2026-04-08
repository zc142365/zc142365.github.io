#!/usr/bin/env python3
"""Generate additional blog posts (geo-routing, utterances, HuggingFace)."""
import json, requests, os, re, time
from datetime import datetime

API_URL = "http://localhost:8080/v1/chat/completions"
MODEL = "gemma-4-26b"
OUTPUT_DIR = os.path.join("content", "ko", "post")
now = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+09:00")

SYSTEM = (
    "너는 개발 블로그 글을 작성하는 한국인 개발자야. "
    "자연스럽고 편안한 문체로 써. '~했다', '~인 것 같다', '~해봤는데' 같은 표현을 써. "
    "절대 '~입니다', '~합니다' 같은 존댓말은 쓰지 마. "
    "실제 경험을 공유하는 느낌으로 써줘. "
    "코드 예시는 공식 문서 레퍼런스만 사용해."
)

POSTS = [
    {
        "slug": "geo-routing-multilingual",
        "title": "GitHub Pages에서 브라우저 언어 기반 자동 라우팅 구현하기",
        "tags": ["JavaScript", "i18n", "GitHub Pages", "Geo-routing", "Hugo"],
        "categories": ["Web"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 한국어로, 사람이 직접 경험하며 쓴 것처럼.

주제: GitHub Pages 다국어 사이트에서 브라우저 언어 기반 자동 리디렉트 구현

내용:
- 다국어 정적 사이트에서 사용자를 자동으로 해당 언어 페이지로 보내고 싶었던 이유
- GitHub Pages는 서버사이드 라우팅 불가 -> 클라이언트 사이드 구현
- navigator.language API로 브라우저 언어 감지
- sessionStorage로 한 세션에 한 번만 리디렉트
- 8개 언어(ko, en, ja, zh-cn, fr, es, ru, ar) 매핑
- Hugo 템플릿에서 홈페이지에만 삽입 (.IsHome)
- 실제 적용 후 경험

코드 예시: MDN Web Docs의 navigator.language + Hugo 공식 템플릿 문법
분량: 1500-2500자, frontmatter 제외""",
    },
    {
        "slug": "utterances-comments",
        "title": "GitHub Issues 기반 블로그 댓글 시스템 utterances 적용기",
        "tags": ["utterances", "GitHub", "Comments", "Blog", "Hugo"],
        "categories": ["Web"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 한국어로, 사람이 직접 경험하며 쓴 것처럼.

주제: Hugo 블로그에 utterances 댓글 시스템 적용하기

내용:
- 블로그에 댓글 기능이 왜 필요했는지
- Disqus, giscus, utterances 비교 후 utterances 선택 이유
- utterances: GitHub Issues 기반, 오픈소스, 무료, 가벼움
- 설치: GitHub App 설치 -> Hugo 테마 params.yml 설정
- repo, issue-term, theme 설정
- 다크모드 자동 전환 (theme: auto)
- 다국어 블로그에서 댓글이 언어별로 분리되는 이점
- GitHub 로그인으로 댓글 가능 -> 개발 블로그에 적합

코드 예시: utterances 공식 문서(https://utteranc.es) 설정 예시
분량: 1500-2500자, frontmatter 제외""",
    },
    {
        "slug": "huggingface-model-quantization",
        "title": "HuggingFace에 LLM 모델 양자화하고 데이터셋 공유하기",
        "tags": ["HuggingFace", "LLM", "Quantization", "EXL2", "GGUF", "GPTQ", "Dataset"],
        "categories": ["AI/ML"],
        "prompt": """다음 주제로 기술 블로그 포스트를 작성해줘. 한국어로, 사람이 직접 경험하며 쓴 것처럼.

주제: HuggingFace에 양자화 모델과 학습 데이터셋 공유하기

내용:
- HuggingFace에 13개 모델과 8개 데이터셋을 올린 경험
- 양자화 포맷 비교: GPTQ vs AWQ vs EXL2 vs GGUF
  - EXL2: 커스텀 bpw 설정 (2.55, 4.2, 4.5, 4.7, 5.0bpw)
  - GPTQ: 4bit 양자화 클래식
  - GGUF: llama.cpp용 CPU/GPU 하이브리드
- Qwen 시리즈 양자화 (Qwen2.5-32B/72B, Qwen3.5-35B)
- Llama-3 모델 양자화
- heretic/abliterated: 검열 제거 모델의 의미와 활용
- Distillation: Claude Opus 4.6에서 증류한 reasoning 데이터셋 (12k 샘플, 한/영)
- SFT 데이터셋: stage1-reasoning (1.3M), stage2-tools (350k)
- 실제 양자화해서 로컬에서 돌려본 경험
- 커뮤니티 반응 (다운로드 수)

코드 예시: exllamav2, llama.cpp, transformers 공식 문서 레퍼런스
분량: 2500-3500자, frontmatter 제외""",
    },
]


def generate(post):
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": post["prompt"]},
        ],
        "temperature": 0.7,
        "max_tokens": 4096,
    }
    resp = requests.post(API_URL, json=payload, timeout=300)
    resp.raise_for_status()
    content = resp.json()["choices"][0]["message"]["content"]
    if content.startswith("```"):
        lines = content.split("\n")
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        content = "\n".join(lines)
    return content


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for i, post in enumerate(POSTS):
        filename = f"{datetime.now().strftime('%Y-%m-%d')}-{post['slug']}.md"
        filepath = os.path.join(OUTPUT_DIR, filename)
        if os.path.exists(filepath):
            print(f"[{i+1}/3] SKIP: {filename}")
            continue
        print(f"[{i+1}/3] Generating: {post['title']}...")
        start = time.time()
        try:
            body = generate(post)
            tags = "\n".join(f"  - {t}" for t in post["tags"])
            cats = "\n".join(f"  - {c}" for c in post["categories"])
            fm = f'---\ntitle: "{post["title"]}"\ndate: {now}\ndraft: false\ntags:\n{tags}\ncategories:\n{cats}\n---\n\n'
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(fm + body)
            elapsed = time.time() - start
            print(f"  -> Done ({elapsed:.0f}s, {len(body)} chars)")
        except Exception as e:
            print(f"  -> ERROR: {e}")
    print("\nDone!")


if __name__ == "__main__":
    main()
