# Cleave Code Analysis Plugin

Adversarial code analysis for Claude Code: identify bugs, security issues, and code quality problems in full codebases or branch changes.

## Features

- **Full codebase analysis**: `/cleave:full` — scan entire repo for issues
- **Branch analysis**: `/cleave:branch` — focus on changes vs base branch (faster, PR-friendly)
- **Configurable severity**: `--threshold {baseline|potential|likely|hostile}`
- **Automated aggregation**: Cleave-issue-aggregator agent deduplicates findings and prioritizes fixes
- **Smart recommendations**: Groups by category (security → logic → quality), estimates effort, suggests fix order

## Requirements

- `cleave` binary installed
  - **Homebrew**: `brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git && brew install atomdrift/tap/cleave`
  - **From source**: `git clone https://codeberg.org/atomdrift/cleave && cd cleave && make install`
  - **Releases**: https://codeberg.org/atomdrift/cleave/releases

- Git repo (for `/cleave:branch`)

## Installation

Add the marketplace and install the plugin:

```bash
claude plugins marketplace add https://github.com/phaedrus1992/claude-plugins
claude plugins install cleave-code-analysis
```

Install the cleave binary:

```bash
brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git
brew install atomdrift/tap/cleave
```

## Quick Start

### Analyze entire codebase

```
/cleave:full
```

Runs cleave on your entire repo, then spawns the aggregator agent to synthesize findings into fix recommendations.

### Analyze changes in current branch

```
/cleave:branch
```

Compares current branch to `origin/main` (default), analyzes only changed files, and suggests fixes.

### Set severity threshold

```
/cleave:full --threshold hostile
/cleave:branch --threshold likely
```

Thresholds:
- `baseline` — all findings (verbose)
- `potential` — medium-risk and above (default)
- `likely` — high-risk and above
- `hostile` — critical only

### Compare to different base branch

```
/cleave:branch --base develop
```

## Components

### Skills

- **`cleave-analysis`**: How to use cleave, what it finds, interpreting results
- **`adversarial-code-review`**: Manual patterns for thinking like an attacker

### Commands (Slash)

- **`/cleave:full`**: Full codebase analysis with configurable threshold
- **`/cleave:branch`**: Branch change analysis with base branch selection

### Agent

- **`cleave-issue-aggregator`**: Parses JSONL findings, deduplicates, prioritizes, synthesizes fix recommendations
  - Auto-triggered after `/cleave:full` or `/cleave:branch`

### Scripts

- **`run-cleave.sh`**: Binary check, invoke cleave with defaults
- **`aggregate-issues.py`**: Categorize findings (Security/Logic/Quality), group by file

## Example Workflow

1. **Run analysis**:
   ```
   /cleave:branch --threshold likely
   ```

2. **Review findings**:
   - Cleave runs on changed files
   - Output piped to `aggregate-issues.py` for categorization
   - Results displayed in console

3. **Get recommendations**:
   - Cleave-issue-aggregator agent parses and synthesizes
   - Produces prioritized fix list with effort estimates
   - Suggests fix order (security first, then logic, then quality)

4. **Implement fixes**:
   - Start with CRITICAL issues (security bugs)
   - Then HIGH issues (logic flaws)
   - Batch similar MEDIUM issues

## Configuration

No setup required — the plugin auto-detects your environment.

### Environment Variables (Optional)

- `CLEAVE_THRESHOLD`: Default severity threshold (baseline/potential/likely/hostile)
  - Default: `potential`

Set in your shell:
```bash
export CLEAVE_THRESHOLD=hostile
```

## Troubleshooting

### "cleave: command not found"

Install cleave:

```bash
brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git
brew install atomdrift/tap/cleave
```

Or build from source:
```bash
git clone https://codeberg.org/atomdrift/cleave
cd cleave
make install
```

### "No findings" or "Threshold too high"

Try lowering the threshold:

```
/cleave:full --threshold baseline
```

### Slow analysis on large repos

Use branch analysis instead (faster):

```
/cleave:branch --threshold potential
```

Or limit to specific directories:

```
/cleave:full --threshold likely src/ tests/
```

(Note: Requires manual implementation of path limiting in commands)

## Philosophy

Cleave answers: **"What can this code do?"** not **"Is this code correct?"**

It reasons across function boundaries, unpacks nested archives, and scores capabilities against 50,000+ behavior rules aligned to threat modeling (MBC/ATT&CK).

Use it to:
- **Catch logic bugs** traditional linters miss
- **Find security issues** before they reach production
- **Review code adversarially** — think like an attacker
- **Establish quality gates** in CI/CD pipelines

## References

- **Cleave repo**: https://codeberg.org/atomdrift/cleave
- **Cleave traits (rules)**: https://codeberg.org/atomdrift/cleave-traits
- **MBC (Malware Behavior Catalog)**: https://github.com/MBCProject/mbc-markdown
- **ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge)**: https://attack.mitre.org/
- **Rizin (disassembly)**: https://github.com/rizinorg/rizin
- **Tree-sitter (AST matching)**: https://tree-sitter.github.io/

## License

This plugin is Apache 2.0 (same as cleave).

## Author

Created for Claude Code via plugin-dev skill.
