# Documentation Updates — Claude Plugins CLI Alignment

## Summary

Updated all installation and quick-start documentation to use the actual `claude plugins` CLI workflow instead of manual git clone + `claude --plugin-dir` pattern.

## CLI Commands Used

The plugin now uses the official Claude plugins CLI:

```bash
# Add marketplace
claude plugins marketplace add https://github.com/phaedrus1992/claude-plugins

# Install plugin
claude plugins install cleave-code-analysis

# Validate plugin (for development)
claude plugins validate ./cleave-code-analysis
```

## Files Updated

1. **QUICKSTART.md**
   - Changed: `git clone` → `claude plugins marketplace add`
   - Changed: `claude --plugin-dir ./cleave-code-analysis` → `claude plugins install cleave-code-analysis`
   - Reorganized steps for clarity

2. **README.md** (root)
   - Updated installation section with marketplace add + install commands
   - Removed git clone pattern

3. **INSTALLATION.md**
   - Added "From Marketplace (Recommended)" section
   - Changed development workflow to use `claude plugins install ./cleave-code-analysis`
   - Added validation step for testing
   - Kept local directory install as fallback

4. **INDEX.md**
   - Updated Getting Started section with marketplace commands
   - Clarified marketplace URL and installation flow

5. **PLUGIN_SUMMARY.md**
   - Updated "From Marketplace" installation instructions
   - Replaced git clone with marketplace commands

6. **cleave-code-analysis/README.md**
   - Added explicit Installation section at the top
   - Updated with marketplace add + install commands
   - Cleaner onboarding flow

## Validation

- ✅ Plugin manifest validates: `claude plugins validate ./cleave-code-analysis`
- ✅ marketplace.json registry exists with correct plugin entry
- ✅ All documentation files consistent with CLI workflow

## How Users Install Now

### New User Flow

1. Add marketplace (one-time):
   ```bash
   claude plugins marketplace add https://github.com/phaedrus1992/claude-plugins
   ```

2. Install plugin:
   ```bash
   claude plugins install cleave-code-analysis
   ```

3. Install cleave binary:
   ```bash
   brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git
   brew install atomdrift/tap/cleave
   ```

4. Use plugin:
   ```
   /cleave:full --threshold likely
   ```

### Developer Local Testing

```bash
# Install from local directory
claude plugins install ./cleave-code-analysis

# Validate manifest
claude plugins validate ./cleave-code-analysis

# Make changes, restart Claude Code
# Changes auto-reload on next session
```

## References

- CLI: `claude plugins --help`
- Marketplace: `claude plugins marketplace --help`
- Plugin Structure: `.claude-plugin/plugin.json`
- Marketplace Registry: `marketplace.json`
