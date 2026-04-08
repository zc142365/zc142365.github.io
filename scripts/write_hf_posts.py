#!/usr/bin/env python3
"""Fetch HuggingFace models/datasets and generate blog posts."""
import requests, os, time, re, json
from datetime import datetime

API_URL = os.getenv("LLM_API_URL", "http://localhost:8080/v1/chat/completions")
MODEL = os.getenv("LLM_MODEL", "gemma-4-26b")
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "ko", "post")
HF_USER = "Jongsim"

SYSTEM = (
    "너는 개발 블로그 글을 작성하는 한국인 개발자야. "
    "자연스럽고 편안한 문체로 써. '~했다', '~인 것 같다', '~해봤는데' 같은 표현을 써. "
    "절대 '~입니다', '~합니다' 같은 존댓말은 쓰지 마. "
    "실제 경험을 공유하는 느낌으로 써줘."
)


def get_hf_models(user):
    """Fetch models from HuggingFace API."""
    resp = requests.get(f"https://huggingface.co/api/models?author={user}&limit=50", timeout=15)
    resp.raise_for_status()
    return resp.json()


def get_hf_datasets(user):
    """Fetch datasets from HuggingFace API."""
    resp = requests.get(f"https://huggingface.co/api/datasets?author={user}&limit=50", timeout=15)
    resp.raise_for_status()
    return resp.json()


def generate_post(prompt):
    """Call LLM to generate blog post."""
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt},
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

    print(f"Fetching HuggingFace data for {HF_USER}...")
    models = get_hf_models(HF_USER)
    datasets = get_hf_datasets(HF_USER)

    print(f"  Models: {len(models)}")
    for m in models:
        dl = m.get("downloads", 0)
        likes = m.get("likes", 0)
        print(f"    - {m['modelId']} (downloads: {dl}, likes: {likes})")

    print(f"  Datasets: {len(datasets)}")
    for d in datasets:
        dl = d.get("downloads", 0)
        likes = d.get("likes", 0)
        print(f"    - {d['id']} (downloads: {dl}, likes: {likes})")

    # Build model summaries
    model_lines = []
    for m in models:
        tags = ", ".join(m.get("tags", [])[:5])
        model_lines.append(
            f"- **{m['modelId']}**: downloads={m.get('downloads',0)}, "
            f"likes={m.get('likes',0)}, tags=[{tags}]"
        )

    dataset_lines = []
    for d in datasets:
        dataset_lines.append(
            f"- **{d['id']}**: downloads={d.get('downloads',0)}, "
            f"likes={d.get('likes',0)}"
        )

    models_text = "\n".join(model_lines)
    datasets_text = "\n".join(dataset_lines)

    prompt = f"""다음은 내 HuggingFace 계정(https://huggingface.co/{HF_USER})에 올린 모델과 데이터셋 목록이야. 
이걸 분석해서 기술 블로그 포스트를 작성해줘.

## 모델 ({len(models)}개)
{models_text}

## 데이터셋 ({len(datasets)}개)
{datasets_text}

다음 내용을 포함해서 써줘:
- 각 모델이 뭔지, 어떤 베이스 모델에서 파생됐는지
- 양자화 포맷별 설명 (EXL2, GGUF, GPTQ의 차이와 각각의 장점)
- bpw(bits per weight) 별 성능/메모리 트레이드오프 경험
- heretic/abliterated 모델이 뭔지 (검열 제거 모델의 의미)
- Distillation 데이터셋: Claude Opus에서 증류한 reasoning 데이터의 의미
- SFT 학습 데이터셋의 구성과 활용
- 왜 이런 모델/데이터셋을 만들어서 공유했는지
- 커뮤니티 반응 (다운로드 수, 좋아요)
- 코드 예시는 exllamav2, llama.cpp, transformers 공식 문서 레퍼런스 사용

분량: 3000-4000자
마크다운 형식, frontmatter 제외"""

    now = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+09:00")
    filename = f"{datetime.now().strftime('%Y-%m-%d')}-huggingface-models-datasets.md"
    filepath = os.path.join(OUTPUT_DIR, filename)

    if os.path.exists(filepath):
        print(f"SKIP (exists): {filename}")
        return

    print(f"\nGenerating HuggingFace overview post...")
    start = time.time()
    body = generate_post(prompt)
    tags = ["HuggingFace", "LLM", "Quantization", "EXL2", "GGUF", "Dataset", "FineTuning"]
    tags_str = "\n".join(f"  - {t}" for t in tags)
    cats_str = "  - AI/ML"
    fm = (
        f'---\ntitle: "내 HuggingFace 모델과 데이터셋 총정리"\n'
        f"date: {now}\ndraft: false\ntags:\n{tags_str}\ncategories:\n{cats_str}\n---\n\n"
    )
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(fm + body)
    elapsed = time.time() - start
    print(f"  -> Done ({elapsed:.0f}s, {len(body)} chars)")
    print(f"  -> Saved: {filepath}")


if __name__ == "__main__":
    main()
