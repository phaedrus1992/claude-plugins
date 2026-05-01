---
name: Cleave Analysis
description: How to use cleave for adversarial code analysis. Trigger this when users ask to analyze code for bugs, security issues, quality problems, or want to understand what cleave can find.
version: 1.0.0
---

# Cleave: Adversarial Code Analysis

Cleave is a static analyzer that answers: "What can this code do?" by scoring it against 50,000+ behavior rules aligned to threat modeling frameworks (MBC and ATT&CK). It's designed to find logic bugs, security flaws, and code quality issues that traditional linters miss.

## When to Use Cleave

- **Before shipping**: Analyze your codebase to catch supply-chain risks, embedded exploits, or unusual patterns
- **Code review**: Use branch analysis to spot adversarial patterns in pull requests
- **Security audit**: Identify capabilities that could be abused or misused
- **Quality gates**: Enforce a minimum bar before merging (no findings above a severity threshold)

## What Cleave Finds

Cleave ranks findings from `baseline` (low risk) to `hostile` (high risk):

- **Security issues**: Hardcoded credentials, unchecked external input, weak crypto, unvalidated deserialization
- **Logic bugs**: Off-by-one errors, race conditions, null pointer dereferences, missing bounds checks
- **Supply-chain risks**: Embedded payloads, suspicious archives, packed binaries, unusual behavior chains
- **Code quality**: Dead code patterns, overly complex functions, anti-patterns for the language

Unlike traditional linters, cleave reasons across function boundaries and unpacks nested archives to find layered threats.

## How to Run Cleave

### Full Codebase Analysis

Analyze your entire repo to establish a baseline:

```bash
cleave --format jsonl --min-crit {threshold} .
```

Thresholds: `baseline` (all), `potential` (medium+), `likely` (high+), `hostile` (critical only)

### Branch Comparison

Analyze only changes in your current branch vs. the base branch:

```bash
cleave --format jsonl --min-crit {threshold} $(git diff origin/main --name-only | tr '\n' ' ')
```

This gives faster feedback during development.

## Interpreting Results

Cleave outputs JSONL (one JSON object per line), with each finding containing:

- **metric**: The behavior being detected (e.g., `hardcoded_credential`, `race_condition`)
- **severity**: `baseline` → `potential` → `likely` → `hostile` (increasing risk)
- **file**: Source file path
- **line**: Line number where the issue occurs
- **description**: Human-readable explanation of what was found
- **evidence**: Code snippet or pattern that triggered the detection

## Next Steps

Use `/cleave:full` to analyze your entire codebase, or `/cleave:branch` to focus on changes in your current branch. The cleave-issue-aggregator agent will parse results, deduplicate findings, prioritize by severity, and synthesize fix recommendations.
