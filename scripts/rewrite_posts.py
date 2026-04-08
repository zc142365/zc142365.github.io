"""Rewrite all 2026-04-08 blog posts in professional tech-blog style."""

import os, sys, json, time, glob, re, requests

# Add hugo-mcp to path for style imports
sys.path.insert(0, r"D:\dev\allinone-bot\hugo-mcp")
from utils.styles import get_system_prompt

CONTENT_DIR = r"D:\dev\jongsim-blog\content\ko\post"
LLM_URL = "http://localhost:8080/v1/chat/completions"


def rewrite_post(filepath, style="tech-blog"):
    sys_prompt = get_system_prompt(style)

    with open(filepath, "r", encoding="utf-8") as f:
        original = f.read()

    parts = original.split("---", 2)
    if len(parts) < 3:
        print(f"  SKIP (no frontmatter): {filepath}")
        return False

    frontmatter = parts[1]
    title = ""
    for line in frontmatter.split("\n"):
        if line.strip().startswith("title:"):
            title = line.split(":", 1)[1].strip().strip('"')
            break

    user_prompt = (
        f"다음 기술 블로그 글을 리라이팅하라.\n"
        f"제목: {title}\n\n"
        f"--- 원본 글 ---\n{original}\n--- 끝 ---\n\n"
        f"프론트매터(--- ... ---)는 그대로 유지하고 본문만 리라이팅한 전체 결과를 출력하라."
    )

    payload = {
        "model": "gemma-4-26b",
        "messages": [
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.5,
        "max_tokens": 6000,
    }

    t0 = time.time()
    try:
        r = requests.post(LLM_URL, json=payload, timeout=300)
        r.raise_for_status()
        content = r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"  ERROR: {e}")
        return False
    elapsed = time.time() - t0

    content = content.strip()
    if content.startswith("```"):
        content = re.sub(r"^```\w*\n?", "", content)
        content = re.sub(r"\n?```\s*$", "", content)
        content = content.strip()

    if not content.startswith("---"):
        content = f"---{frontmatter}---\n\n{content}"

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content + "\n")

    chars = len(content)
    print(f"  OK ({elapsed:.0f}s, {chars} chars)")
    return True


def main():
    style = sys.argv[1] if len(sys.argv) > 1 else "tech-blog"
    posts = sorted(glob.glob(os.path.join(CONTENT_DIR, "2026-04-08-*.md")))
    print(f"Style: {style}")
    print(f"Found {len(posts)} posts to rewrite\n")

    ok, fail = 0, 0
    for p in posts:
        name = os.path.basename(p)
        print(f"[{ok+fail+1}/{len(posts)}] {name}")
        if rewrite_post(p, style):
            ok += 1
        else:
            fail += 1

    print(f"\nDone: {ok} OK, {fail} FAIL")


if __name__ == "__main__":
    main()
