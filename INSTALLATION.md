# Installation & Testing Guide

## Quick Install

### From Marketplace (Recommended)

```bash
claude plugins marketplace add https://github.com/phaedrus1992/claude-plugins
claude plugins install cleave-code-analysis
```

Then in Claude Code, try:
```
/cleave:full --threshold potential
/cleave:branch --threshold likely
```

### Install from Local Directory

If you're developing or testing locally:

```bash
claude plugins install ./cleave-code-analysis
```

Or copy to the plugins directory:

```bash
cp -r ./cleave-code-analysis ~/.claude-plugin/plugins/
```

## Pre-Installation Checklist

Before using the cleave plugin, ensure:

- [ ] `cleave` binary is installed
  ```bash
  brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git
  brew install atomdrift/tap/cleave
  ```

- [ ] Git repo is initialized (for `/cleave:branch`)
  ```bash
  git init
  git add .
  git commit -m "initial commit"
  ```

- [ ] Base branch exists (for `/cleave:branch`)
  ```bash
  git branch -a | grep main
  ```

## Testing Checklist

### 1. Verify Plugin Loads

In Claude Code, check `/help`:
```
/help
```

You should see:
- Command: `/cleave:full`
- Command: `/cleave:branch`

And available skills should include:
- Cleave Analysis
- Adversarial Code Review

### 2. Test `/cleave:full`

```
/cleave:full --threshold hostile
```

Expected output:
- Console message: "Running cleave (threshold: hostile, mode: full)..."
- JSONL findings (or "No findings" if code is clean)
- Aggregator agent processes findings
- Markdown report with categorized issues

### 3. Test `/cleave:branch`

```
/cleave:branch --threshold likely
```

Expected output:
- Detects base branch (origin/main by default)
- Lists changed files
- Analyzes only changed files
- Aggregator report for branch changes

### 4. Test Skill Triggering

Ask Claude:
```
How would I use cleave to analyze my codebase?
```

Expected: Cleave-analysis skill should trigger with guidance.

```
What patterns should I look for when reviewing code adversarially?
```

Expected: Adversarial-code-review skill should trigger with checklist.

### 5. Test Agent

Run an analysis and verify the cleave-issue-aggregator agent:
- Parses JSONL output ✓
- Groups by category (Security/Logic/Quality) ✓
- Sorts by severity ✓
- Provides fix recommendations ✓

## Troubleshooting

### "cleave: command not found"

```bash
brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git
brew install atomdrift/tap/cleave
```

### Plugin doesn't appear in /help

- Restart Claude Code
- Verify `.claude-plugin/plugin.json` exists
- Check plugin manifest syntax: `jq . ~/.claude-plugin/plugins/cleave-code-analysis/.claude-plugin/plugin.json`

### Commands won't execute

Check that `run-cleave.sh` is executable:
```bash
chmod +x ~/git/claude-plugins/cleave-code-analysis/scripts/run-cleave.sh
chmod +x ~/git/claude-plugins/cleave-code-analysis/scripts/aggregate-issues.py
```

### "No changed files" on `/cleave:branch`

You're on the base branch itself. Create a feature branch:
```bash
git checkout -b feature/test
echo "test" > test.txt
git add test.txt
git commit -m "test change"
/cleave:branch
```

## Next Steps

1. **Copy to plugin directory**:
   ```bash
   cp -r ~/git/claude-plugins/cleave-code-analysis ~/.claude-plugin/plugins/
   ```

2. **Enable in Claude Code settings**:
   - Go to Settings → Plugins
   - Enable "cleave-code-analysis"

3. **Start using**:
   ```
   /cleave:full --threshold likely
   ```

4. **Create marketplace listing** (optional):
   - Add to marketplace registry
   - Publish to package manager
   - Share with others

## Development

To iterate on the plugin while developing:

1. Edit files in `cleave-code-analysis/`
2. Test with `claude plugins install ./cleave-code-analysis`
3. Restart Claude Code to reload
4. Validate with `claude plugins validate ./cleave-code-analysis`
5. Commit changes: `git add -A && git commit -m "..."`
6. Push to your fork and submit PR to `phaedrus1992/claude-plugins`

## Distribution

### As Local Plugin

Share the directory:
```bash
cp -r ~/git/claude-plugins/cleave-code-analysis /path/to/user/plugins/
```

### As GitHub Release

```bash
cd ~/git/claude-plugins
git tag v0.1.0
git push origin v0.1.0
gh release create v0.1.0 --title "Cleave Code Analysis v0.1.0"
```

### Via Marketplace

Update marketplace registry and share `marketplace.json`.

---

**Questions?** Check the plugin README or cleave documentation:
- https://codeberg.org/atomdrift/cleave
- https://codeberg.org/atomdrift/cleave-traits
