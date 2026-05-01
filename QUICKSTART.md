# Quick Start: Cleave Code Analysis Plugin

## 60-Second Setup

### 1. Add Marketplace
```bash
claude plugins marketplace add https://github.com/phaedrus1992/claude-plugins
```

### 2. Install Plugin
```bash
claude plugins install cleave-code-analysis
```

### 3. Install Cleave Binary
```bash
brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git
brew install atomdrift/tap/cleave
```

### 4. Use It
```
/cleave:full --threshold likely
/cleave:branch --threshold potential
```

## What You Get

```
/cleave:full
├─ Analyze entire codebase
├─ Parse findings as JSONL
├─ Run cleave-issue-aggregator agent
└─ Get prioritized fix recommendations

/cleave:branch
├─ Compare current branch to origin/main
├─ Analyze only changed files (faster)
├─ Run aggregator agent
└─ Get PR-ready recommendations
```

## Learn More

- **Full docs**: `cleave-code-analysis/README.md`
- **Installation guide**: `INSTALLATION.md`
- **Plugin summary**: `PLUGIN_SUMMARY.md`
- **Cleave repo**: https://codeberg.org/atomdrift/cleave

## Common Commands

```bash
# Full analysis - all findings
/cleave:full --threshold baseline

# Full analysis - critical only
/cleave:full --threshold hostile

# Branch analysis - default (origin/main)
/cleave:branch

# Branch analysis - high priority + above
/cleave:branch --threshold likely

# Branch analysis - custom base
/cleave:branch --base develop --threshold potential
```

## If Something Goes Wrong

1. **"cleave: command not found"**
   ```bash
   brew install atomdrift/tap/cleave
   ```

2. **Plugin doesn't appear**
   - Restart Claude Code
   - Check: `jq . ~/git/claude-plugins/cleave-code-analysis/.claude-plugin/plugin.json`

3. **No findings**
   - Your code might be clean
   - Try: `/cleave:full --threshold baseline`

## Next Steps

- [ ] Install cleave
- [ ] Test plugin locally
- [ ] Run `/cleave:full` on a repo
- [ ] Try `/cleave:branch` on a feature branch
- [ ] Review recommended fixes
- [ ] Read skills: "How do I use cleave?" / "What patterns should I look for?"

---

**Ready?** Clone the marketplace and run the plugin:
```bash
git clone https://github.com/phaedrus1992/claude-plugins.git
cd claude-plugins
claude --plugin-dir ./cleave-code-analysis
```
