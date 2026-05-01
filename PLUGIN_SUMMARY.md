# Cleave Code Analysis Plugin — Implementation Summary

## What Was Built

A complete Claude Code plugin for adversarial code analysis using cleave.

### Plugin Location
```
~/git/claude-plugins/cleave-code-analysis/
```

### Plugin Components

| Component | Type | Count | Files |
|-----------|------|-------|-------|
| **Skills** | Knowledge/guidance | 2 | cleave-analysis, adversarial-code-review |
| **Commands** | Slash commands | 2 | /cleave:full, /cleave:branch |
| **Agents** | Autonomous analysis | 1 | cleave-issue-aggregator |
| **Scripts** | Helpers | 2 | run-cleave.sh, aggregate-issues.py |
| **Documentation** | README | 1 | README.md + INSTALLATION.md |

### Directory Structure
```
cleave-code-analysis/
├── .claude-plugin/
│   └── plugin.json              # Manifest
├── skills/
│   ├── cleave-analysis/         # How to use cleave
│   └── adversarial-code-review/ # Manual review patterns
├── commands/
│   ├── full.md                  # /cleave:full
│   └── branch.md                # /cleave:branch
├── agents/
│   └── cleave-issue-aggregator.md # Parse & prioritize findings
├── scripts/
│   ├── run-cleave.sh            # Binary check, run cleave
│   └── aggregate-issues.py      # Categorize JSONL findings
└── README.md                    # Full documentation
```

## Features

### 1. Full Codebase Analysis (`/cleave:full`)
- Scans entire repository
- Configurable severity threshold
- Auto-aggregates findings
- Synthesizes fix recommendations

### 2. Branch Change Analysis (`/cleave:branch`)
- Compares to base branch (default: origin/main)
- Analyzes only changed files (faster)
- Perfect for pull request review
- Customizable base branch (`--base develop`)

### 3. Configurable Thresholds
- `baseline` — All findings (verbose)
- `potential` — Medium+ (default, recommended)
- `likely` — High+ (critical systems)
- `hostile` — Critical only (quick check)

### 4. Automated Issue Aggregation
The cleave-issue-aggregator agent:
- Parses JSONL output from cleave
- Deduplicates findings
- Groups by category: Security → Logic → Quality
- Sorts by severity
- Synthesizes prioritized fix recommendations
- Estimates effort per fix
- Suggests fix order

### 5. Guidance Skills
- **cleave-analysis**: What cleave finds, how to interpret results
- **adversarial-code-review**: Manual patterns for thinking like an attacker

## Technology Stack

- **Cleave**: Binary static analyzer (Rust-based)
- **JSONL**: Streaming JSON for findings
- **Shell**: Binary check and invocation (`run-cleave.sh`)
- **Python 3**: Categorization and parsing (`aggregate-issues.py`)
- **Markdown**: Skills, commands, documentation

## Installation

### From Marketplace

```bash
claude plugins marketplace add https://github.com/phaedrus1992/claude-plugins
claude plugins install cleave-code-analysis
```

Marketplace: https://github.com/phaedrus1992/claude-plugins

### Prerequisites
- `cleave` binary: `brew install atomdrift/tap/cleave`
- Git repo (for `/cleave:branch`)

## Usage Examples

### Full Analysis
```
/cleave:full
/cleave:full --threshold hostile
/cleave:full --threshold likely
```

### Branch Analysis
```
/cleave:branch
/cleave:branch --base develop
/cleave:branch --threshold likely
```

### Get Guidance
```
How do I use cleave?
→ Triggers cleave-analysis skill

What patterns should I look for?
→ Triggers adversarial-code-review skill
```

## Workflow

1. User runs `/cleave:full` or `/cleave:branch`
2. Plugin checks cleave is installed
3. Cleave analyzes code, outputs JSONL
4. `aggregate-issues.py` categorizes findings
5. `cleave-issue-aggregator` agent:
   - Parses JSONL
   - Deduplicates
   - Prioritizes
   - Synthesizes recommendations
6. User gets actionable fix plan

## Quality Assurance

✓ Manifest validated (plugin.json)
✓ All components present (skills, commands, agents, scripts)
✓ README with full documentation
✓ INSTALLATION guide with troubleshooting
✓ Helper scripts created
✓ Binary check implemented
✓ Error handling for missing cleave

## Next Steps

### For Testing
1. Read INSTALLATION.md
2. Test locally: `cc --plugin-dir ./cleave-code-analysis`
3. Run through test checklist

### For Distribution
1. Create GitHub repo: github.com/your-org/claude-plugins
2. Push cleave plugin + marketplace
3. Tag v0.1.0
4. Create release
5. Share marketplace.json

### For Enhancement (Future)
- Add support for limiting scope: `/cleave:full src/ tests/`
- Parallel analysis for large repos
- Integration with CI/CD (GitHub Actions hook)
- Custom rule definitions
- Comparative analysis across branches

## File Inventory

### Plugin Files
- `.claude-plugin/plugin.json` — 384B, manifest
- `skills/cleave-analysis/SKILL.md` — 1.8K, usage guidance
- `skills/adversarial-code-review/SKILL.md` — 3.2K, review patterns
- `commands/full.md` — 2.1K, full analysis command
- `commands/branch.md` — 2.0K, branch analysis command
- `agents/cleave-issue-aggregator.md` — 3.8K, issue synthesis
- `scripts/run-cleave.sh` — 1.2K, binary check + invocation
- `scripts/aggregate-issues.py` — 2.6K, JSONL parsing
- `README.md` — 4.9K, documentation
- **Total**: ~22K (lean, focused plugin)

### Marketplace Files
- `marketplace.json` — 1.8K, plugin registry
- `README.md` — 2.3K, marketplace overview
- `INSTALLATION.md` — 4.2K, test & install guide
- `PLUGIN_SUMMARY.md` — This file

## Manifest

```json
{
  "name": "cleave-code-analysis",
  "version": "0.1.0",
  "description": "Adversarial code analysis using cleave - identify bugs, security issues, and code quality problems in full codebases or branch changes",
  "author": {
    "name": "Phaedrus",
    "email": "phaedrus1992x@gmail.com"
  },
  "keywords": ["code-analysis", "security", "quality", "adversarial", "cleave"]
}
```

## Contact & Support

- **Plugin**: Cleave Code Analysis v0.1.0
- **Author**: Claude Code Plugin System
- **Location**: ~/git/claude-plugins/cleave-code-analysis/
- **Cleave Docs**: https://codeberg.org/atomdrift/cleave
- **Cleave Repo**: https://codeberg.org/atomdrift/cleave

---

**Status**: ✓ Complete and validated

Plugin is ready for testing and distribution.
