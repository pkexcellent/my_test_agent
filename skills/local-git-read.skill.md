# Skill: Local Git Repository Reader (Fallback)

## Purpose

Access repository history and file content from a local clone when remote GitHub access is unavailable.

## Required inputs

- Path to local repository clone.

## Supported actions

- Show recent commits.
- Show diff for a commit.
- Read a file at a specific revision.

## Local command helpers

- `python3 scripts/read-local-git.py commits /path/to/repo 20`
- `python3 scripts/read-local-git.py show /path/to/repo <commit-sha>`
- `python3 scripts/read-local-git.py file /path/to/repo <ref> path/to/file`

## Notes

- This skill is the default fallback for private repository analysis.
- It does not require network access once the repo is cloned.
- Set `LOCAL_GIT_FALLBACK_REPO` to enable automatic fallback in `scripts/data-router.py`.
