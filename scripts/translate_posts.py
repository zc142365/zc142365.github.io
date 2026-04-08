"""
translate_posts.py - Auto-translate Hugo blog posts using local LLM.

Usage:
    python scripts/translate_posts.py [--force]

Reads all posts from content/ko/post/, translates to en and ja,
saves translated files into content/{lang}/post/.
Skips already-translated files unless --force is passed.
"""

import os
import sys
import re
import json
import time
import argparse
import requests
from pathlib import Path

BLOG_ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = BLOG_ROOT / "content" / "ko" / "post"

# Multi-LLM backend configuration
LLM_BACKENDS = {
    "local": {
        "label": "Local LLM (llama-server)",
        "url": "http://localhost:8080/v1/chat/completions",
        "model": "gemma-4-26b",
        "api_key": "sk-no-key",
    },
    "openai": {
        "label": "OpenAI",
        "url": "https://api.openai.com/v1/chat/completions",
        "model": "gpt-4o-mini",
        "api_key": os.getenv("OPENAI_API_KEY", ""),
    },
    "anthropic": {
        "label": "Anthropic (via OpenRouter)",
        "url": "https://openrouter.ai/api/v1/chat/completions",
        "model": "anthropic/claude-3-haiku",
        "api_key": os.getenv("OPENROUTER_API_KEY", ""),
    },
    "ollama": {
        "label": "Ollama (local)",
        "url": "http://localhost:11434/v1/chat/completions",
        "model": "llama3.1",
        "api_key": "ollama",
    },
    "github": {
        "label": "GitHub Models",
        "url": "https://models.inference.ai.azure.com/chat/completions",
        "model": "gpt-4o-mini",
        "api_key": os.getenv("GITHUB_TOKEN", ""),
    },
    "custom": {
        "label": "Custom OpenAI-compatible",
        "url": os.getenv("CUSTOM_LLM_URL", "http://localhost:8080/v1/chat/completions"),
        "model": os.getenv("CUSTOM_LLM_MODEL", "default"),
        "api_key": os.getenv("CUSTOM_LLM_KEY", "sk-no-key"),
    },
}

DEFAULT_BACKEND = os.getenv("TRANSLATE_BACKEND", "local")
LLM_URL = LLM_BACKENDS[DEFAULT_BACKEND]["url"]

TARGET_LANGS = {
    "en": {
        "name": "English",
        "dir": BLOG_ROOT / "content" / "en" / "post",
    },
    "ja": {
        "name": "Japanese",
        "dir": BLOG_ROOT / "content" / "ja" / "post",
    },
    "zh": {
        "name": "Simplified Chinese",
        "dir": BLOG_ROOT / "content" / "zh" / "post",
    },
    "fr": {
        "name": "French",
        "dir": BLOG_ROOT / "content" / "fr" / "post",
    },
    "es": {
        "name": "Spanish",
        "dir": BLOG_ROOT / "content" / "es" / "post",
    },
    "ru": {
        "name": "Russian",
        "dir": BLOG_ROOT / "content" / "ru" / "post",
    },
    "ar": {
        "name": "Arabic",
        "dir": BLOG_ROOT / "content" / "ar" / "post",
    },
}

SYSTEM_PROMPT = """You are a professional translator for a software development blog.
Translate the following blog post from Korean to {lang_name}.

Rules:
- Translate ALL content including the YAML frontmatter (title, summary, description, tags, categories).
- Keep the YAML frontmatter structure EXACTLY the same (same keys, same format).
- Do NOT translate: date, slug, URLs, code blocks, technical terms that are commonly used in English (API, Docker, Kubernetes, etc.).
- Keep markdown formatting intact.
- The translation should sound natural, as if originally written in {lang_name}.
- Output ONLY the translated markdown file content. No explanations."""


def read_post(path):
    return path.read_text(encoding="utf-8")


def translate_text(text, lang_code, lang_name, backend=None):
    """Send post content to LLM for translation. Supports multiple backends."""
    if backend is None:
        backend = DEFAULT_BACKEND
    
    be = LLM_BACKENDS[backend]
    prompt = SYSTEM_PROMPT.format(lang_name=lang_name)

    payload = {
        "model": be["model"],
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": text},
        ],
        "temperature": 0.3,
        "max_tokens": 8192,
    }

    headers = {"Content-Type": "application/json"}
    if be["api_key"]:
        headers["Authorization"] = f"Bearer {be['api_key']}"

    try:
        resp = requests.post(be["url"], json=payload, headers=headers, timeout=300)
        resp.raise_for_status()
        result = resp.json()
        content = result["choices"][0]["message"]["content"]

        # Strip markdown code fences if LLM wrapped the output
        content = re.sub(r"^```(?:markdown|md|yaml)?\s*\n", "", content)
        content = re.sub(r"\n```\s*$", "", content)

        return content.strip()
    except Exception as e:
        print(f"  Translation failed: {e}")
        return ""


def main():
    parser = argparse.ArgumentParser(description="Translate Hugo blog posts using LLM")
    parser.add_argument("--force", action="store_true", help="Re-translate existing files")
    parser.add_argument("--backend", default=DEFAULT_BACKEND, choices=LLM_BACKENDS.keys(),
                        help=f"LLM backend to use (default: {DEFAULT_BACKEND})")
    parser.add_argument("--url", help="Override LLM API URL")
    parser.add_argument("--model", help="Override model name")
    parser.add_argument("--api-key", help="Override API key")
    parser.add_argument("--langs", nargs="+", help="Only translate to these languages")
    parser.add_argument("--list-backends", action="store_true", help="List available backends")
    args = parser.parse_args()

    if args.list_backends:
        print("Available LLM backends:")
        for k, v in LLM_BACKENDS.items():
            marker = " (default)" if k == DEFAULT_BACKEND else ""
            print(f"  {k:12s} - {v['label']}{marker}")
            print(f"               URL:   {v['url']}")
            print(f"               Model: {v['model']}")
        return

    # Apply overrides
    backend = args.backend
    if args.url:
        LLM_BACKENDS[backend]["url"] = args.url
    if args.model:
        LLM_BACKENDS[backend]["model"] = args.model
    if args.api_key:
        LLM_BACKENDS[backend]["api_key"] = args.api_key

    be = LLM_BACKENDS[backend]
    print(f"Backend: {be['label']} ({backend})")
    print(f"Model:   {be['model']}")
    print(f"URL:     {be['url']}")

    if not SOURCE_DIR.exists():
        print(f"Source dir not found: {SOURCE_DIR}")
        sys.exit(1)

    source_files = sorted(SOURCE_DIR.glob("*.md"))
    source_files = [f for f in source_files if f.name != "_index.md"]

    if not source_files:
        print("No posts found to translate.")
        return

    # Filter target languages if specified
    targets = TARGET_LANGS
    if args.langs:
        targets = {k: v for k, v in TARGET_LANGS.items() if k in args.langs}

    lang_names = ", ".join(f"{v['name']} ({k})" for k, v in targets.items())
    print(f"Found {len(source_files)} posts to translate.")
    print(f"Target languages: {lang_names}")
    print()

    total = 0
    skipped = 0

    for post_file in source_files:
        post_name = post_file.name
        source_text = read_post(post_file)

        for lang_code, lang_info in targets.items():
            target_path = lang_info["dir"] / post_name

            if target_path.exists() and not args.force:
                skipped += 1
                continue

            print(f"  Translating {post_name} -> {lang_code}...", end=" ", flush=True)
            start = time.time()

            translated = translate_text(source_text, lang_code, lang_info["name"], backend)

            if translated:
                target_path.parent.mkdir(parents=True, exist_ok=True)
                target_path.write_text(translated, encoding="utf-8")
                elapsed = time.time() - start
                print(f"OK ({elapsed:.1f}s)")
                total += 1
            else:
                print("SKIPPED (translation error)")

    print(f"\nDone! Translated: {total}, Skipped: {skipped}")


if __name__ == "__main__":
    main()
