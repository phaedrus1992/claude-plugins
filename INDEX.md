# Claude Plugins Marketplace — Index

## Repository Structure

```
~/git/claude-plugins/
├── cleave-code-analysis/          # Adversarial code analysis plugin
│   ├── .claude-plugin/
│   │   └── plugin.json
│   ├── skills/
│   │   ├── cleave-analysis/
│   │   └── adversarial-code-review/
│   ├── commands/
│   │   ├── full.md
│   │   └── branch.md
│   ├── agents/
│   │   └── cleave-issue-aggregator.md
│   ├── scripts/
│   │   ├── run-cleave.sh
│   │   └── aggregate-issues.py
│   └── README.md
├── marketplace.json               # Plugin registry
├── README.md                      # Marketplace overview
├── QUICKSTART.md                  # 60-second setup
├── INSTALLATION.md                # Testing & installation guide
├── PLUGIN_SUMMARY.md              # Technical summary
├── INDEX.md                       # This file
└── .gitignore
```

## Quick Navigation

### For Users

1. **Want to try it?** → `QUICKSTART.md`
2. **Installing?** → `INSTALLATION.md`
3. **Need docs?** → `cleave-code-analysis/README.md`
4. **In Claude Code?** → `/help` to see commands and skills

### For Developers

1. **How it works?** → `PLUGIN_SUMMARY.md`
2. **Plugin registry?** → `marketplace.json`
3. **Full docs?** → `README.md`
4. **Source code?** → `cleave-code-analysis/` directory

### For Plugin Creators

1. **Adding a plugin?** → See `PLUGIN_SUMMARY.md` "Distribution" section
2. **Plugin structure?** → Any subdirectory in `cleave-code-analysis/` as template
3. **Updating registry?** → Edit `marketplace.json`

## Plugin: Cleave Code Analysis

| Property | Value |
|----------|-------|
| **Name** | Cleave Code Analysis |
| **Version** | 0.1.0 |
| **Status** | Ready for use |
| **Author** | Claude Code Plugin |
| **License** | Apache 2.0 |
| **Purpose** | Adversarial code analysis |
| **Commands** | `/cleave:full`, `/cleave:branch` |
| **Skills** | 2 (cleave-analysis, adversarial-code-review) |
| **Agents** | 1 (cleave-issue-aggregator) |
| **Scripts** | 2 (run-cleave.sh, aggregate-issues.py) |

### Features
- ✓ Full codebase analysis
- ✓ Branch change analysis
- ✓ Configurable severity thresholds
- ✓ Automated issue aggregation
- ✓ Prioritized fix recommendations
- ✓ Effort estimation

### Requirements
- `cleave` binary (install via Homebrew)
- Git repo (for `/cleave:branch`)

### Getting Started
```bash
# 1. Add marketplace
claude plugins marketplace add https://github.com/phaedrus1992/claude-plugins

# 2. Install plugin
claude plugins install cleave-code-analysis

# 3. Install cleave binary
brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git
brew install atomdrift/tap/cleave

# 4. Use it
/cleave:full --threshold likely
/cleave:branch --threshold potential
```

Marketplace: https://github.com/phaedrus1992/claude-plugins

## File Sizes

| File/Directory | Size | Purpose |
|---|---|---|
| `cleave-code-analysis/` | ~35K | Plugin directory |
| `cleave-code-analysis/.claude-plugin/plugin.json` | 384B | Manifest |
| `cleave-code-analysis/skills/` | ~5K | Knowledge skills |
| `cleave-code-analysis/commands/` | ~4K | Slash commands |
| `cleave-code-analysis/agents/` | ~4K | Issue aggregator |
| `cleave-code-analysis/scripts/` | ~4K | Helper scripts |
| `cleave-code-analysis/README.md` | ~5K | Documentation |
| `marketplace.json` | ~2K | Plugin registry |
| Root documentation | ~15K | Setup & guides |
| **Total** | ~60K | Entire marketplace |

## Marketplace Registry

See `marketplace.json` for:
- Plugin metadata (name, version, author)
- Plugin discovery (tags, category)
- Installation paths
- Component inventory

Format:
```json
{
  "version": "1.0.0",
  "plugins": [
    {
      "id": "cleave-code-analysis",
      "name": "Cleave Code Analysis",
      "version": "0.1.0",
      ...
    }
  ]
}
```

## Testing Checklist

- [ ] Cleave binary installed: `which cleave`
- [ ] Plugin loads: `/help` shows `/cleave:full` and `/cleave:branch`
- [ ] Skills visible: "How do I use cleave?" triggers skill
- [ ] `/cleave:full` works: produces findings or "No findings"
- [ ] `/cleave:branch` works: analyzes changed files
- [ ] Agent parses output: categorizes and prioritizes findings
- [ ] Recommendations clear: actionable fix suggestions

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "cleave: command not found" | `brew install atomdrift/tap/cleave` |
| Plugin doesn't appear | Restart Claude Code |
| Commands won't execute | `chmod +x scripts/*.sh scripts/*.py` |
| No findings | Try `--threshold baseline` |
| Slow on large repos | Use `/cleave:branch` instead |

See `INSTALLATION.md` for detailed troubleshooting.

## Contributing

To add a new plugin:

1. Create new directory: `./my-plugin/`
2. Follow structure: `.claude-plugin/plugin.json`, `skills/`, `commands/`, etc.
3. Add to `marketplace.json`
4. Update this `INDEX.md`
5. Commit and tag release

See `PLUGIN_SUMMARY.md` "Distribution" for details.

## References

- **Cleave**: https://codeberg.org/atomdrift/cleave
- **Cleave traits**: https://codeberg.org/atomdrift/cleave-traits
- **MBC**: https://github.com/MBCProject/mbc-markdown
- **ATT&CK**: https://attack.mitre.org/

---

**Last Updated**: 2026-05-01  
**Marketplace Version**: 1.0.0
