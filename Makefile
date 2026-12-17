# Makefile for common development tasks
# Usage:
#   make help            - Show this help message
#   make test            - Run tests (pytest)
#   make docs            - Build documentation (Sphinx)
#   make docs-make       - Build documentation with Sphinx (without docs cleanup)
#   make docs-clean      - Clean auto-copied documentation files from docs/
#   make docs-deploy     - Build and deploy documentation to GitHub Pages (default remote: origin)
#   make docs-deploy-upstream - Build and force-deploy documentation to GitHub Pages on upstream
#   make clean           - Remove build/test artifacts
#   make clear-caches    - Delete all LLM caches and model lists (for a clean slate)
#   make git-clean       - Clean up merged local branches and prune deleted remotes
#   make git-prune-local-preview - Preview local branches merged into main that would be deleted
#   make git-prune-origin-preview - Preview origin branches merged into origin/main that would be deleted
#   make git-prune-local - Delete local branches merged into main (except main/gh-pages)
#   make git-prune-origin - Delete origin branches merged into origin/main (except main/gh-pages)
#   make git-sync            - Sync main branch with upstream
#   make git-sync-feature    - Sync and rebase a feature/release branch onto main (usage: make git-sync-feature BRANCH=release/0.2.0)
#   make release         - Tag and push a release (usage: make release VERSION=x.y.z BRANCH=release/x.y.z)
#   make delete-release  - Delete a release tag locally and on remotes (usage: make delete-release VERSION=x.y.z)
#   make build           - Build a distribution package for PyPI
#   make pypi-prep       - Sync requirements and generate README-pypi.md before build
#   make build-test      - Build and test install the package in a fresh venv
#   make pypi-release    - Upload the built package to PyPI
#   make testpypi-release - Upload the built package to TestPyPI
#   make bump-version    - Bump project version metadata
#   make run-local       - Run cag using local source (development mode)
#   make run-installed   - Run cag using installed package (production mode)
#
# Note: This Makefile assumes you have the necessary Python dependencies installed (e.g., pytest, Sphinx) and that you have set up git remotes correctly for syncing and releasing.
#
# Targets are ordered by typical workflow: testing, documentation, cleaning, git maintenance, syncing, and releasing.
#
# The Makefile targets are explained in more detail in the DEV_GUIDE.md
#
# If you add a new target, please also add it to the help target and the DEV_GUIDE.md for consistency and ease of use for other developers.
#
# Caution: Some commands (like git-prune-origin, release, and delete-release) can delete remote branches/tags or modify shared history. Always review the scripts they call (in scripts/dev/) to ensure they do what you expect before running these commands.

# Phony targets (not actual files)
.PHONY: help test docs docs-make docs-clean docs-deploy docs-deploy-upstream clean git-clean git-prune-local-preview git-prune-origin-preview git-prune-local git-prune-origin clear-caches git-sync git-sync-feature release delete-release build pypi-prep build-test pypi-release testpypi-release bump-version run-local run-installed

# Show available Makefile commands
help:
	@echo "Available targets:"
	@echo "  help             - Show this help message"
	@echo "  test             - Run tests (pytest)"
	@echo "  docs             - Build documentation (Sphinx)"
	@echo "  docs-make        - Build documentation with Sphinx (without docs cleanup)"
	@echo "  docs-clean       - Clean auto-copied documentation files from docs/"
	@echo "  docs-deploy      - Build and deploy documentation to GitHub Pages (REMOTE=origin by default)"
	@echo "  docs-deploy-upstream - Build and force-deploy docs to upstream gh-pages"
	@echo "  clean            - Remove build/test artifacts"
	@echo "  clear-caches     - Delete all LLM caches and model lists (for a clean slate)"
	@echo "  git-clean        - Clean up merged local branches and prune deleted remotes"
	@echo "  git-prune-local-preview  - Preview local branches merged into main that would be deleted"
	@echo "  git-prune-origin-preview - Preview origin branches merged into origin/main that would be deleted"
	@echo "  git-prune-local  - Delete local branches merged into main (except main/gh-pages)"
	@echo "  git-prune-origin - Delete origin branches merged into origin/main (except main/gh-pages)"
	@echo "  git-sync         - Sync main branch with upstream"
	@echo "  git-sync-feature - Sync and rebase a feature/release branch onto main (usage: make git-sync-feature BRANCH=release/0.2.0)"
	@echo "  release          - Tag and push a release (usage: make release VERSION=x.y.z BRANCH=release/x.y.z)"
	@echo "  delete-release   - Delete a release tag locally and on remotes (usage: make delete-release VERSION=x.y.z)"
	@echo "  build            - Build a distribution package for PyPI (python -m build)"
	@echo "  pypi-prep        - Sync requirements and generate README-pypi.md before build"
	@echo "  build-test       - Build and test install the package in a fresh venv"
	@echo "  pypi-release     - Upload the built package to PyPI (twine upload dist/*)"
	@echo "  testpypi-release - Upload the built package to TestPyPI (twine upload --repository testpypi dist/*)"
	@echo "  bump-version     - Bump the project version (usage: make bump-version part=patch|minor|major)"
	@echo "  run-local        - Run cag using local source (development mode)"
	@echo "  run-installed    - Run cag using installed package (production mode)"
	@echo "Use 'make <target>' to run a specific target. For targets that require additional variables (like release and git-sync-feature), include them as shown in the usage instructions."

# Run all tests (requires pytest)
test:
	@echo "Running tests with pytest..."
	PYTHONPATH=src:scripts:scripts/dev pytest
	@echo "...done running tests with pytest."


# Build documentation (requires Sphinx, in docs/)
#
# Cleanup must follow the build, including when make is run with -j.
docs: docs-make
	$(MAKE) docs-clean

# Build documentation with Sphinx (in docs/)
docs-make:
	@echo "Building documentation with Sphinx..."
	python3 scripts/dev/docs.py
	PYTHONPATH=.. sphinx-build -b html docs docs/_build/html
	@echo "..done building documentation with Sphinx. Output in docs/_build/html/"

# Remove all auto-copied documentation files from docs/
docs-clean:
	@echo "Cleaning auto-copied documentation files from docs/..."
	python3 scripts/dev/docs-clean.py
	@echo "..done cleaning auto-copied documentation files from docs/"

# Build and deploy documentation to GitHub Pages
#
# NOTE: This target uses Make's dependency chaining to ensure docs are always built before deployment.
# This is preferred over calling $(MAKE) or make within a target.
#
# Usage:
#   make docs-deploy                           # deploy to origin
#   make docs-deploy REMOTE=upstream FORCE=1  # force deploy to upstream
REMOTE ?= origin
FORCE ?= 0

docs-deploy: docs
	@echo "Deploying documentation to GitHub Pages..."
	# Deploys documentation to GitHub Pages.
	# If you see a worktree error (gh-pages already used), the deployment script will attempt to clean up lingering worktrees automatically.
	# Manual cleanup: git worktree remove /tmp/gh-pages-xxxx...
	python3 scripts/dev/docs-deploy.py --remote "$(REMOTE)" $(if $(filter 1 true yes on,$(FORCE)),--force,)
	@echo "...done deploying documentation to GitHub Pages."

# Force deploy docs to upstream gh-pages branch.
# This overwrites upstream gh-pages history and should be used with caution.
docs-deploy-upstream: docs
	@echo "Force deploying documentation to upstream gh-pages..."
	python3 scripts/dev/docs-deploy.py --remote upstream --force
	@echo "...done deploying documentation to GitHub Pages on upstream."

# Remove build/test artifacts
clean:
	@echo "Cleaning build and test artifacts..."
	python3 scripts/dev/clean.py
	@echo "...done cleaning build and test artifacts."

# Delete all LLM caches and model lists (for a clean slate)
clear-caches:
	@echo "Clearing all LLM caches and model lists..."
	python3 scripts/dev/clear-caches.py
	@echo "...done clearing all LLM caches and model lists."
	
# Clean up merged local branches and prune deleted remotes (safe)
git-clean:
	@echo "Starting git cleanup of merged branches and pruned remotes..."
	@echo "Switching to main branch for safe cleanup..."
	@git checkout main
	@echo "Deleting local branches already merged to main..."
	@git branch --merged main | grep -vE '(^\*|main|gh-pages)' | xargs -r git branch -d
	@echo "Pruning deleted remote branches..."
	@git fetch --prune
	@echo "Git cleanup complete. Merged branches deleted and remotes pruned."

# Preview local branches merged into main while preserving main and gh-pages
git-prune-local-preview:
	@echo "Previewing local branches merged into main (excluding main and gh-pages)..."
	@BRANCHES="$$(git branch --merged main | sed 's/^[ *]*//' | grep -vE '^(main|gh-pages)$$' || true)"; \
	if [ -n "$$BRANCHES" ]; then \
		printf "%s\n" $$BRANCHES; \
	else \
		echo "No merged local branches to delete."; \
	fi
	@echo "...done previewing merged local branches."

# Preview remote origin branches merged into origin/main while preserving main and gh-pages
git-prune-origin-preview:
	@echo "Previewing origin branches merged into origin/main (excluding main and gh-pages)..."
	@echo "Fetching/pruning origin refs..."
	@git fetch --prune origin
	@BRANCHES="$$(git branch -r --merged origin/main | sed 's/^[ *]*//' | grep '^origin/' | grep -v -- '->' | grep -vE '^origin/(HEAD|main|gh-pages)$$' | sed 's#^origin/##' || true)"; \
	if [ -n "$$BRANCHES" ]; then \
		printf "%s\n" $$BRANCHES; \
	else \
		echo "No merged origin branches to delete."; \
	fi
	@echo "...done previewing merged origin branches."

# Delete local branches merged into main while preserving main and gh-pages
git-prune-local:
	@echo "Pruning local branches merged into main (excluding main and gh-pages)..."
	@echo "Switching to main branch for safe cleanup..."
	@git checkout main
	@echo "Branches to delete:"
	@BRANCHES="$$(git branch --merged main | sed 's/^[ *]*//' | grep -vE '^(main|gh-pages)$$' || true)"; \
	if [ -n "$$BRANCHES" ]; then \
		printf "%s\n" $$BRANCHES; \
		for branch in $$BRANCHES; do \
			git branch -d "$$branch"; \
		done; \
	else \
		echo "No merged local branches to delete."; \
	fi
	@echo "...done pruning merged local branches."

# Delete remote origin branches merged into origin/main while preserving main and gh-pages
git-prune-origin:
	@echo "Pruning origin branches merged into origin/main (excluding main and gh-pages)..."
	@echo "Fetching/pruning origin refs..."
	@git fetch --prune origin
	@echo "Origin branches to delete:"
	@BRANCHES="$$(git branch -r --merged origin/main | sed 's/^[ *]*//' | grep '^origin/' | grep -v -- '->' | grep -vE '^origin/(HEAD|main|gh-pages)$$' | sed 's#^origin/##' || true)"; \
	if [ -n "$$BRANCHES" ]; then \
		printf "%s\n" $$BRANCHES; \
		for branch in $$BRANCHES; do \
			git push origin --delete "$$branch"; \
		done; \
	else \
		echo "No merged origin branches to delete."; \
	fi
	@echo "...done pruning merged origin branches."


# Sync your main branch with upstream
git-sync:
	@echo "Syncing main branch with upstream and origin..."
	git fetch upstream
	git fetch origin
	git checkout main
	git merge upstream/main
	git pull origin main
	git push origin main
	@echo "...done syncing main branch with upstream and origin."

# Sync and rebase a feature/release branch with main
# Usage: make git-sync-feature BRANCH=release/0.2.0
git-sync-feature:
	@echo "Syncing and rebasing branch $(BRANCH) with main..."
	python3 scripts/dev/git-sync-feature.py --branch $(BRANCH)
	@echo "...done syncing and rebasing branch $(BRANCH) with main."


# Make a tag release on GitHub (usage: make release VERSION=x.y.z BRANCH=release/x.y.z)
release:
	@echo "Making a tag release on GitHub for version $(VERSION) from branch $(BRANCH)..."
	@if [ -z "$(VERSION)" ]; then \
		echo "Error: VERSION variable not set. Usage: make release VERSION=x.y.z BRANCH=release/x.y.z"; \
		exit 1; \
	fi
	@if [ -z "$(BRANCH)" ]; then \
		echo "Error: BRANCH variable not set. Usage: make release VERSION=x.y.z BRANCH=release/x.y.z"; \
		exit 1; \
	fi
	python3 scripts/dev/release.py --version $(VERSION) --branch $(BRANCH)
	@echo "...done making a tag release on GitHub for version $(VERSION) from branch $(BRANCH)."

# Delete a release tag locally and on remotes (usage: make delete-release VERSION=x.y.z)
delete-release:
	@echo "Deleting release tag version $(VERSION) locally and on remotes..."
	@if [ -z "$(VERSION)" ]; then \
		echo "Error: VERSION variable not set. Usage: make delete-release VERSION=x.y.z"; \
		exit 1; \
	fi
	git tag -d v$(VERSION) || true
	git push origin :refs/tags/v$(VERSION)
	git push upstream :refs/tags/v$(VERSION)
	@echo "...done deleting release tag version $(VERSION) locally and on remotes."

# Build a distribution package for PyPI (auto-sync README and requirements)
build: clean pypi-prep
	@echo "Building a distribution package for PyPI..."
	python3 -m build
	@echo "...done building a distribution package for PyPI. Output in dist/"

# Prepare PyPI packaging: sync requirements and generate README
pypi-prep:
	@echo "Syncing requirements and generating PyPI README..."
	python3 scripts/dev/sync_requirements_for_pypi.py
	python3 scripts/dev/generate_pypi_readme.py
	@echo "...done prepping for PyPI packaging."

# Build and test install the package in a fresh venv
build-test: build
	@echo "Building and test installing the package in a fresh venv..."
	python3 scripts/dev/build-test.py
	@echo "...done building and test installing the package in a fresh venv."

# Upload the built package to PyPI
pypi-release: build
	@echo "Uploading the built package to PyPI..."
	twine upload dist/*
	@echo "...done uploading the built package to PyPI."

# Upload the built package to TestPyPI
testpypi-release: build
	@echo "Uploading the built package to TestPyPI..."
	twine upload --repository testpypi dist/*
	@echo "...done uploading the built package to TestPyPI."

# Bump version everywhere (patch by default; use 'make bump-version part=minor' or 'part=major' for other bumps)
bump-version:
	bump2version --allow-dirty --list $${part:-patch}

# Run cag using local source (development mode)
# Writes all artefacts under data/output/experiments/<timestamp>/.
run-local:
	PYTHONPATH=src python3 -m cag --outdir data/output/experiments

# Run cag using installed package (production mode)
run-installed:
	python3 -m cag --outdir data/output/experiments