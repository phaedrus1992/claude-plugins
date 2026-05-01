---
name: cleave-branch
description: Analyze only changes in current branch vs base branch
argument-hint: "[--base {branch}] [--threshold {baseline|potential|likely|hostile}]"
allowed-tools: ["Bash", "Read"]
model: sonnet
---

# /cleave:branch — Branch Change Analysis

Analyze only the files changed in your current branch compared to the base branch. Faster and more focused than full analysis for pull request review.

## Usage

```
/cleave:branch                                  # Compare to origin/main (default)
/cleave:branch --base develop                   # Compare to origin/develop
/cleave:branch --threshold hostile              # Only critical issues in changes
```

## What Happens

1. Gets list of files changed between current branch and base branch
2. Checks if `cleave` is installed (fails gracefully with setup instructions if missing)
3. Runs cleave only on changed files with JSONL output
4. Spawns the cleave-issue-aggregator agent to:
   - Analyze findings in changed code only
   - Prioritize by severity
   - Synthesize fix recommendations
   - Flag any issues that might have been introduced by your changes

## Base Branch Resolution

- `--base main`: Compare to `origin/main` (or `main` if no remote)
- `--base develop`: Compare to `origin/develop` (or `develop` if no remote)
- Default: `origin/main` (GitHub standard)

## Thresholds

- **baseline**: All findings in changed code
- **potential**: Medium-risk and above (recommended)
- **likely**: High-risk and above
- **hostile**: Critical only

Default: `potential`

## Example Output

The aggregator will produce:

```
Analyzing 8 changed files (schema.py, api.py, utils.py, test_api.py, ...)

Found 12 issues introduced or worsened by this branch:
  - 2 critical (security): new hardcoded secret in api.py:67
  - 3 high (logic): race condition in cache update logic
  - 4 medium (quality): style issues
  - 3 low (baseline): notes on patterns

Fixes needed before merge:
1. [CRITICAL] Remove API key from api.py:67
2. [HIGH] Protect shared state in utils.py:120-145 with mutex
3. [MEDIUM] Remove unused import in schema.py:8
...
```

## When to Use

- **During development**: Quick feedback on changes before pushing
- **Before opening PR**: Ensure no new issues are introduced
- **Code review**: Fast analysis of what changed vs full codebase
- **CI/CD gate**: Enforce that new code passes cleave

## Requirements

- `cleave` binary installed
- Git repo with clean working tree (or stash changes first)
- Current branch not on base branch (need comparison target)

## Troubleshooting

- **"Not a git repo"**: Run from a git repository root
- **"No changed files"**: You're on the base branch itself — create a feature branch first
- **"cleave: command not found"**: Install via `brew install atomdrift/tap/cleave` or see https://codeberg.org/atomdrift/cleave#quick-start
- **Slow analysis**: Depends on number of changed files; try limiting scope or use `/cleave:full` instead
