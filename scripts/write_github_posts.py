#!/usr/bin/env python3
"""Fetch GitHub repos and generate blog posts about own (non-fork) projects."""
import requests, os, time, re, json
from datetime import datetime

API_URL = os.getenv("LLM_API_URL", "http://localhost:8080/v1/chat/completions")
MODEL = os.getenv("LLM_MODEL", "gemma-4-26b")
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "ko", "post")
GH_USER = "zc142365"

SYSTEM = (
    "너는 개발 블로그 글을 작성하는 한국인 개발자야. "
    "자연스럽고 편안한 문체로 써. '~했다', '~인 것 같다', '~해봤는데' 같은 표현을 써. "
    "절대 '~입니다', '~합니다' 같은 존댓말은 쓰지 마. "
    "실제 경험을 공유하는 느낌으로 써줘. "
    "GitHub 코드 예시를 포함해도 됨."
)


def get_repos():
    """Fetch all public repos for the user."""
    repos = requests.get(
        f"https://api.github.com/users/{GH_USER}/repos?per_page=100&sort=updated"
    ).json()
    return repos


def get_repo_readme(owner, name):
    """Try to fetch README content."""
    try:
        resp = requests.get(
            f"https://api.github.com/repos/{owner}/{name}/readme",
            headers={"Accept": "application/vnd.github.v3.raw"},
            timeout=10,
        )
        if resp.status_code == 200:
            return resp.text[:3000]
    except:
        pass
    return ""


def get_repo_languages(owner, name):
    """Get languages used in repo."""
    try:
        resp = requests.get(f"https://api.github.com/repos/{owner}/{name}/languages", timeout=10)
        if resp.status_code == 200:
            return resp.json()
    except:
        pass
    return {}


def generate_post(title, prompt):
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
    repos = get_repos()

    # Filter: own repos (not fork) + portainer-fork
    own_repos = [r for r in repos if not r["fork"] or "portainer" in r["name"].lower()]

    # Skip repos that are just github pages or too small
    skip_names = {"zc142365.github.io"}  # already covered in blog migration post

    print(f"Found {len(own_repos)} repos (own + portainer-fork)")
    print("=" * 60)

    for r in own_repos:
        name = r["name"]
        if name in skip_names:
            print(f"SKIP (excluded): {name}")
            continue

        status = "FORK" if r["fork"] else "OWN"
        lang = r.get("language") or "-"
        desc = r.get("description") or "No description"
        print(f"  {status:4s} | {name:40s} | {lang:12s} | {desc[:50]}")

    print()

    # Group small/related repos into one post, big repos get their own
    # For now, create one combined post about GitHub projects
    repo_details = []
    for r in own_repos:
        name = r["name"]
        if name in skip_names:
            continue
        readme = get_repo_readme(GH_USER, name)
        langs = get_repo_languages(GH_USER, name)
        repo_details.append({
            "name": name,
            "description": r.get("description") or "",
            "language": r.get("language") or "",
            "languages": langs,
            "fork": r["fork"],
            "url": r["html_url"],
            "stars": r.get("stargazers_count", 0),
            "readme_excerpt": readme[:1000] if readme else "",
            "created": r.get("created_at", "")[:10],
            "updated": r.get("updated_at", "")[:10],
        })

    # Build prompt with all repo info
    repo_summaries = []
    for rd in repo_details:
        langs_str = ", ".join(rd["languages"].keys()) if rd["languages"] else rd["language"]
        fork_note = " (Portainer fork - Docker 관리 UI 커스터마이징)" if rd["fork"] else ""
        summary = f"- **{rd['name']}**{fork_note}: {rd['description']}\n  언어: {langs_str}, URL: {rd['url']}\n  생성: {rd['created']}, 업데이트: {rd['updated']}"
        if rd["readme_excerpt"]:
            summary += f"\n  README 발췌: {rd['readme_excerpt'][:200]}..."
        repo_summaries.append(summary)

    repos_text = "\n".join(repo_summaries)

    prompt = f"""다음은 내 GitHub에 올라간 프로젝트 목록이야. 이걸 분석해서 기술 블로그 포스트를 작성해줘.

{repos_text}

다음 내용을 포함해서 써줘:
- 각 프로젝트가 뭘 하는 건지, 어떤 기술을 썼는지
- 왜 만들었는지, 어떤 문제를 해결하려고 했는지
- GitHub에 코드를 올린 이유와 오픈소스 경험
- portainer-fork는 Docker/Kubernetes 관리 UI를 왜 fork해서 커스터마이징했는지
- 프로젝트별로 배운 점이나 느낀 점
- 코드 예시는 GitHub 레포에서 가져와도 됨 (공개 코드니까)

분량: 3000-4000자
마크다운 형식, frontmatter 제외"""

    now = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+09:00")
    filename = f"{datetime.now().strftime('%Y-%m-%d')}-github-projects-overview.md"
    filepath = os.path.join(OUTPUT_DIR, filename)

    if os.path.exists(filepath):
        print(f"SKIP (exists): {filename}")
        return

    print(f"Generating GitHub projects overview post...")
    start = time.time()
    body = generate_post("GitHub 프로젝트 정리", prompt)
    tags_str = "\n".join(f"  - {t}" for t in ["GitHub", "OpenSource", "Portfolio", "Python", "TypeScript"])
    cats_str = "\n".join(f"  - {c}" for c in ["Portfolio"])
    fm = f'---\ntitle: "내 GitHub 프로젝트 총정리: 오픈소스 포트폴리오"\ndate: {now}\ndraft: false\ntags:\n{tags_str}\ncategories:\n{cats_str}\n---\n\n'

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(fm + body)
    elapsed = time.time() - start
    print(f"  -> Done ({elapsed:.0f}s, {len(body)} chars)")
    print(f"  -> Saved: {filepath}")


if __name__ == "__main__":
    main()
