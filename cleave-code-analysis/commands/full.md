---
name: cleave-full
description: Analyze entire codebase with cleave
argument-hint: "[--threshold {baseline|potential|likely|hostile}]"
allowed-tools: ["Bash", "Read"]
model: sonnet
---

# /cleave:full — Full Codebase Analysis

Analyze your entire codebase using cleave to identify bugs, security issues, and code quality problems.

## Usage

```
/cleave:full                                    # All findings
/cleave:full --threshold hostile               # Only critical issues
/cleave:full --threshold likely                # High-priority issues
```

## What Happens

1. Checks if `cleave` is installed (fails gracefully with setup instructions if missing)
2. Runs cleave on the current directory with JSONL output
3. Parses the JSONL findings into a structured report
4. Spawns the cleave-issue-aggregator agent to:
   - Deduplicate findings across the codebase
   - Group by severity and issue type
   - Synthesize prioritized fix recommendations
   - Suggest which issues to tackle first

## Thresholds

- **baseline**: All findings (verbose, for deep review)
- **potential**: Medium-risk and above (recommended for standard use)
- **likely**: High-risk and above (for critical systems)
- **hostile**: Critical findings only (quick check before shipping)

Default: `potential`

## Example Output

The aggregator will produce:

```
Found 47 issues across 12 files:
  - 3 critical (security): hardcoded credentials, unsafe deserialization
  - 9 high (logic): race conditions, bounds checking
  - 15 medium (quality): unused variables, anti-patterns
  - 20 low (baseline): stylistic observations

Recommended fixes:
1. [CRITICAL] Remove hardcoded AWS key from config.py:42
2. [HIGH] Add mutex around cache access in cache.go:100-150
3. [HIGH] Validate user input before SQL query in api.py:234
...
```

## Requirements

- `cleave` binary installed (Homebrew or `make install`)
- Git repo (for baseline branch comparison if desired)
- Read permissions on source files

## Troubleshooting

- **"cleave: command not found"**: Install via `brew install atomdrift/tap/cleave` or see https://codeberg.org/atomdrift/cleave#quick-start
- **"No findings"**: Your code might be clean, or threshold is too high — try `--threshold baseline`
- **Slow analysis**: Cleave can be I/O-heavy on large repos; be patient or limit scope with `/cleave:branch`
