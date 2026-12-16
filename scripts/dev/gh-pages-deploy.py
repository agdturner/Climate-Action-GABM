"""
Script to build and deploy documentation to GitHub Pages.
"""

# Standard library imports
import os
import shutil
import subprocess
import tempfile
import uuid
import logging
from logging.handlers import RotatingFileHandler

# Logging setup
ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
LOG_DIR = os.path.join(ROOT, 'data', 'logs', 'docs')
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, 'gh-pages-deploy.log')
logger = logging.getLogger("gh-pages-deploy")
logger.setLevel(logging.INFO)
handler = RotatingFileHandler(LOG_FILE, maxBytes=512*1024, backupCount=3)
formatter = logging.Formatter('%(asctime)s %(levelname)s %(message)s')
handler.setFormatter(formatter)
if not logger.hasHandlers():
    logger.addHandler(handler)

# Check for existing gh-pages worktree in /tmp and remove it if found
import glob
tmp_dir = tempfile.gettempdir()
existing_worktrees = glob.glob(os.path.join(tmp_dir, "gh-pages-*") )
for wt in existing_worktrees:
    # Check if this worktree is actually for gh-pages
    try:
        with open(os.path.join(wt, ".git"), "r") as f:
            if "gh-pages" in f.read():
                logger.info(f"Removing existing gh-pages worktree: {wt}")
                subprocess.run(["git", "worktree", "remove", wt], check=False)
    except Exception:
        pass

# Prepare a unique temporary gh-pages directory path (do not create it yet)
gh_pages_dir = os.path.join(tmp_dir, f"gh-pages-{uuid.uuid4().hex}")
logger.info(f"Preparing gh-pages worktree at {gh_pages_dir}")

def _git_check(*args):
    return subprocess.run(
        ["git", *args],
        check=True,
        capture_output=True,
        text=True,
    )


def _git_try(*args):
    return subprocess.run(
        ["git", *args],
        check=False,
        capture_output=True,
        text=True,
    )


def _prepare_gh_pages_worktree(worktree_path):
    """
    Create a gh-pages worktree even when the branch does not yet exist.
    """
    has_local = _git_try("show-ref", "--verify", "refs/heads/gh-pages").returncode == 0
    has_remote = _git_try("show-ref", "--verify", "refs/remotes/origin/gh-pages").returncode == 0

    if has_local:
        logger.info("Adding gh-pages worktree from local branch.")
        _git_check("worktree", "add", worktree_path, "gh-pages")
        return

    if has_remote:
        logger.info("Adding gh-pages worktree from origin/gh-pages.")
        _git_check("worktree", "add", "-B", "gh-pages", worktree_path, "origin/gh-pages")
        return

    logger.info("No gh-pages branch found; creating orphan gh-pages worktree.")
    _git_check("worktree", "add", "--detach", worktree_path)
    _git_check("-C", worktree_path, "checkout", "--orphan", "gh-pages")
    _git_try("-C", worktree_path, "rm", "-rf", ".")


logger.info("Adding gh-pages worktree...")
_prepare_gh_pages_worktree(gh_pages_dir)

def copy_contents(src, dst):
    """
    Recursively copy contents from src to dst, creating dst if it doesn't exist.
    """
    os.makedirs(dst, exist_ok=True)
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(dst, item)
        if os.path.isdir(s):
            logger.info(f"Copying directory: {s} -> {d}")
            copy_contents(s, d)
        else:
            logger.info(f"Copying file: {s} -> {d}")
            shutil.copy2(s, d)

# Copy built docs to gh-pages directory
src_dir = os.path.join("docs", "_build", "html")
for item in os.listdir(src_dir):
    s = os.path.join(src_dir, item)
    d = os.path.join(gh_pages_dir, item)
    if os.path.isdir(s):
        copy_contents(s, d)
    else:
        logger.info(f"Copying file: {s} -> {d}")
        shutil.copy2(s, d)

# Ensure GitHub Pages serves Sphinx underscore paths (e.g. _static, _sources).
nojekyll_path = os.path.join(gh_pages_dir, ".nojekyll")
if not os.path.exists(nojekyll_path):
    logger.info("Creating .nojekyll marker in gh-pages root.")
    with open(nojekyll_path, "w", encoding="utf-8"):
        pass

# Git commands to commit and push changes
logger.info("Adding files to git...")
subprocess.run(["git", "-C", gh_pages_dir, "add", "."], check=True)
has_changes = subprocess.run(
    ["git", "-C", gh_pages_dir, "diff", "--cached", "--quiet"],
    check=False,
).returncode != 0
if has_changes:
    logger.info("Committing changes...")
    subprocess.run(["git", "-C", gh_pages_dir, "commit", "-m", "Update docs"], check=True)
    logger.info("Pushing to origin gh-pages...")
    subprocess.run(["git", "-C", gh_pages_dir, "push", "origin", "gh-pages"], check=True)
else:
    logger.info("No staged docs changes; nothing to commit/push.")
logger.info("Removing worktree...")
subprocess.run(["git", "worktree", "remove", gh_pages_dir], check=True)
logger.info("gh-pages-deploy.py completed successfully.")