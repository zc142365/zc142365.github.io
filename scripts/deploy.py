#!/usr/bin/env python3
"""Deploy jongsim-blog to GitHub Pages.

Usage:
    python scripts/deploy.py                  # Build and deploy
    python scripts/deploy.py --skip-build     # Deploy existing public/ without rebuilding
    python scripts/deploy.py --no-verify      # Skip post-deploy verification

This script:
1. Runs `hugo --minify` to build the site into public/
2. Creates a temporary git repo with an orphan gh-pages branch
3. Copies built files + .nojekyll into it
4. Force-pushes to the gh-pages branch of the remote repo
5. Triggers a GitHub Pages build via `gh api`
6. Verifies the site is live (retries up to 60s)
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

SITE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_DIR = os.path.join(SITE_DIR, "public")
DEPLOY_BRANCH = "gh-pages"


def get_repo_info() -> str:
    """Auto-detect GitHub repo from git remote."""
    try:
        url = subprocess.run(
            ["git", "config", "--get", "remote.origin.url"],
            capture_output=True, text=True, check=True, cwd=SITE_DIR,
        ).stdout.strip()
        url = url.rstrip("/")
        if url.endswith(".git"):
            url = url[:-4]
        if ":" in url and "@" in url:
            return url.split(":")[-1]
        return "/".join(url.split("/")[-2:])
    except subprocess.CalledProcessError:
        print("ERROR: Could not detect remote. Set git remote origin first.")
        sys.exit(1)


def build_site():
    """Run Hugo build."""
    print("=== Building site ===")
    if os.path.exists(PUBLIC_DIR):
        shutil.rmtree(PUBLIC_DIR)
    result = subprocess.run(
        ["hugo", "--minify"],
        cwd=SITE_DIR, capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"Hugo build failed:\n{result.stderr}")
        sys.exit(1)

    # Count generated files
    count = sum(len(files) for _, _, files in os.walk(PUBLIC_DIR))
    print(f"Built {count} files into public/")

    if not os.path.exists(os.path.join(PUBLIC_DIR, "index.html")):
        print("ERROR: index.html not found in public/. Build may have failed.")
        sys.exit(1)


def deploy(repo: str, message: str):
    """Deploy public/ to gh-pages branch."""
    print(f"=== Deploying to {repo} (branch: {DEPLOY_BRANCH}) ===")
    tmp_dir = tempfile.mkdtemp(prefix="hugo-deploy-")
    try:
        # Init orphan branch
        subprocess.run(["git", "init"], cwd=tmp_dir, capture_output=True, check=True)
        subprocess.run(
            ["git", "checkout", "--orphan", DEPLOY_BRANCH],
            cwd=tmp_dir, capture_output=True, check=True,
        )

        # Copy built files
        for item in os.listdir(PUBLIC_DIR):
            src = os.path.join(PUBLIC_DIR, item)
            dst = os.path.join(tmp_dir, item)
            if os.path.isdir(src):
                shutil.copytree(src, dst)
            else:
                shutil.copy2(src, dst)

        # Add .nojekyll
        with open(os.path.join(tmp_dir, ".nojekyll"), "w") as f:
            f.write("")

        # Commit
        env = {
            **os.environ,
            "GIT_AUTHOR_NAME": "hugo-deploy",
            "GIT_COMMITTER_NAME": "hugo-deploy",
            "GIT_AUTHOR_EMAIL": "deploy@jongsim-blog",
            "GIT_COMMITTER_EMAIL": "deploy@jongsim-blog",
        }
        subprocess.run(["git", "add", "-A"], cwd=tmp_dir, capture_output=True, check=True)
        subprocess.run(
            ["git", "commit", "-m", message],
            cwd=tmp_dir, capture_output=True, check=True, env=env,
        )

        # Push
        push_url = f"https://github.com/{repo}.git"
        subprocess.run(
            ["git", "remote", "add", "origin", push_url],
            cwd=tmp_dir, capture_output=True, check=True,
        )
        result = subprocess.run(
            ["git", "push", "--force", "origin", DEPLOY_BRANCH],
            cwd=tmp_dir, capture_output=True, text=True,
        )
        if result.returncode != 0:
            print(f"Push failed: {result.stderr}")
            sys.exit(1)
        print("Push succeeded.")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def configure_pages(repo: str):
    """Configure GitHub Pages source via gh CLI."""
    try:
        subprocess.run(
            ["gh", "api", f"repos/{repo}/pages", "-X", "PUT", "--input", "-"],
            input=f'{{"source":{{"branch":"{DEPLOY_BRANCH}","path":"/"}}}}',
            capture_output=True, text=True, check=True,
        )
        print(f"Pages configured: branch={DEPLOY_BRANCH}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Warning: Could not configure Pages via gh CLI (may already be configured)")


def trigger_build(repo: str):
    """Trigger a GitHub Pages build."""
    try:
        subprocess.run(
            ["gh", "api", f"repos/{repo}/pages/builds", "-X", "POST"],
            capture_output=True, text=True,
        )
        print("Pages build triggered.")
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass


def verify_deployment(repo: str):
    """Verify the site is live."""
    owner, repo_name = repo.split("/")
    is_user = repo_name.lower() == f"{owner.lower()}.github.io"
    url = f"https://{owner}.github.io" if is_user else f"https://{owner}.github.io/{repo_name}"

    print(f"=== Verifying {url} ===")
    for attempt in range(6):
        time.sleep(10)
        try:
            req = urllib.request.Request(url + "/", headers={"Cache-Control": "no-cache"})
            resp = urllib.request.urlopen(req, timeout=10)
            if resp.status == 200:
                print(f"✓ Site is live! ({url})")
                return True
        except Exception:
            print(f"  Attempt {attempt + 1}/6 - not yet live...")
    print("⚠ Site not responding after 60s. Check GitHub Pages settings.")
    return False


def main():
    parser = argparse.ArgumentParser(description="Deploy jongsim-blog to GitHub Pages")
    parser.add_argument("--skip-build", action="store_true", help="Skip Hugo build")
    parser.add_argument("--no-verify", action="store_true", help="Skip deployment verification")
    parser.add_argument("--message", "-m", default="Deploy site", help="Commit message")
    args = parser.parse_args()

    repo = get_repo_info()
    print(f"Repo: {repo}")

    if not args.skip_build:
        build_site()

    deploy(repo, args.message)
    configure_pages(repo)
    trigger_build(repo)

    if not args.no_verify:
        verify_deployment(repo)

    print("=== Done ===")


if __name__ == "__main__":
    main()
