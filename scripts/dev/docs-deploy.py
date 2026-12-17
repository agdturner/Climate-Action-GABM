"""
Script to deploy built documentation to GitHub Pages.
"""

import argparse
import glob
import logging
import os
import shutil
import subprocess
import tempfile
import uuid
from logging.handlers import RotatingFileHandler


ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
LOG_DIR = os.path.join(ROOT, "data", "logs", "docs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "gh-pages-deploy.log")
logger = logging.getLogger("gh-pages-deploy")
logger.setLevel(logging.INFO)
handler = RotatingFileHandler(LOG_FILE, maxBytes=512 * 1024, backupCount=3)
formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
handler.setFormatter(formatter)
if not logger.hasHandlers():
    logger.addHandler(handler)


def _git_check(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        check=True,
        capture_output=True,
        text=True,
    )


def _git_try(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        check=False,
        capture_output=True,
        text=True,
    )


def copy_contents(src: str, dst: str) -> None:
    os.makedirs(dst, exist_ok=True)
    for item in os.listdir(src):
        source_item = os.path.join(src, item)
        destination_item = os.path.join(dst, item)
        if os.path.isdir(source_item):
            logger.info("Copying directory: %s -> %s", source_item, destination_item)
            copy_contents(source_item, destination_item)
        else:
            logger.info("Copying file: %s -> %s", source_item, destination_item)
            shutil.copy2(source_item, destination_item)


def cleanup_existing_gh_pages_worktrees() -> None:
    tmp_dir = tempfile.gettempdir()
    existing_worktrees = glob.glob(os.path.join(tmp_dir, "gh-pages-*"))
    for worktree_path in existing_worktrees:
        try:
            with open(os.path.join(worktree_path, ".git"), "r", encoding="utf-8") as file:
                if "gh-pages" in file.read():
                    logger.info("Removing existing gh-pages worktree: %s", worktree_path)
                    subprocess.run(
                        ["git", "worktree", "remove", worktree_path],
                        check=False,
                    )
        except OSError:
            continue


def _prepare_gh_pages_worktree(worktree_path: str, remote: str) -> None:
    has_local = _git_try("show-ref", "--verify", "refs/heads/gh-pages").returncode == 0
    has_remote = _git_try(
        "show-ref",
        "--verify",
        f"refs/remotes/{remote}/gh-pages",
    ).returncode == 0

    if has_local:
        logger.info("Adding gh-pages worktree from local branch.")
        _git_check("worktree", "add", worktree_path, "gh-pages")
        return

    if has_remote:
        logger.info("Adding gh-pages worktree from %s/gh-pages.", remote)
        _git_check("worktree", "add", "-B", "gh-pages", worktree_path, f"{remote}/gh-pages")
        return

    logger.info("No gh-pages branch found; creating orphan gh-pages worktree.")
    _git_check("worktree", "add", "--detach", worktree_path)
    _git_check("-C", worktree_path, "checkout", "--orphan", "gh-pages")
    _git_try("-C", worktree_path, "rm", "-rf", ".")


def deploy(remote: str, force: bool) -> None:
    cleanup_existing_gh_pages_worktrees()
    tmp_dir = tempfile.gettempdir()
    gh_pages_dir = os.path.join(tmp_dir, f"gh-pages-{uuid.uuid4().hex}")
    logger.info("Preparing gh-pages worktree at %s", gh_pages_dir)
    logger.info("Adding gh-pages worktree...")
    _prepare_gh_pages_worktree(gh_pages_dir, remote)

    try:
        source_dir = os.path.join("docs", "_build", "html")
        for item in os.listdir(source_dir):
            source_item = os.path.join(source_dir, item)
            destination_item = os.path.join(gh_pages_dir, item)
            if os.path.isdir(source_item):
                copy_contents(source_item, destination_item)
            else:
                logger.info("Copying file: %s -> %s", source_item, destination_item)
                shutil.copy2(source_item, destination_item)

        nojekyll_path = os.path.join(gh_pages_dir, ".nojekyll")
        if not os.path.exists(nojekyll_path):
            logger.info("Creating .nojekyll marker in gh-pages root.")
            with open(nojekyll_path, "w", encoding="utf-8"):
                pass

        logger.info("Adding files to git...")
        subprocess.run(["git", "-C", gh_pages_dir, "add", "."], check=True)
        has_changes = (
            subprocess.run(
                ["git", "-C", gh_pages_dir, "diff", "--cached", "--quiet"],
                check=False,
            ).returncode
            != 0
        )

        if has_changes:
            logger.info("Committing changes...")
            subprocess.run(
                ["git", "-C", gh_pages_dir, "commit", "-m", "Update docs"],
                check=True,
            )
            push_command = ["git", "-C", gh_pages_dir, "push"]
            if force:
                push_command.append("--force")
            push_command.extend([remote, "gh-pages"])
            logger.info("Pushing to %s gh-pages (force=%s)...", remote, force)
            subprocess.run(push_command, check=True)
        else:
            logger.info("No staged docs changes; nothing to commit/push.")
    finally:
        logger.info("Removing worktree...")
        subprocess.run(["git", "worktree", "remove", gh_pages_dir], check=True)

    logger.info("docs-deploy.py completed successfully.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Deploy built docs to gh-pages.")
    parser.add_argument(
        "--remote",
        default="origin",
        help="Git remote to push gh-pages to (default: origin).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force push gh-pages to the target remote.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    deploy(arguments.remote, arguments.force)
