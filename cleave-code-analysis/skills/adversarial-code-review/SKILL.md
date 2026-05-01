---
name: Adversarial Code Review
description: How to review code like an adversary - think like a threat actor before running automated tools. Use this when users want to manually spot security issues, logic flaws, or quality problems in code.
version: 1.0.0
---

# Adversarial Code Review: Manual Patterns

Adversarial code review means thinking like an attacker: *How could this code be exploited or misused?* This skill teaches manual patterns to look for before (or alongside) running automated tools like cleave.

## Core Adversarial Mindset

When reviewing code, ask:

1. **What assumptions does this code make?** (About input, timing, state, external systems)
2. **What happens if those assumptions break?** (Malformed input, race condition, missing file, timeout)
3. **What's the blast radius if something goes wrong?** (Local crash, data loss, privilege escalation, remote code execution)
4. **Can an attacker cause the bad case intentionally?** (Craft input, manipulate timing, corrupt state)

## Manual Review Checklist

### Input & Boundaries

- [ ] **Untrusted input**: Does code validate/sanitize all external input? (User input, network data, files, environment variables)
- [ ] **Bounds checking**: Arrays/buffers — are indices validated? Any off-by-one errors?
- [ ] **Type confusion**: Could numeric overflow wrap around? String parsed as code?
- [ ] **Injection flaws**: SQL, shell, template injection from concatenated strings?

### State & Concurrency

- [ ] **Race conditions**: Shared state without locks? Time-of-check to time-of-use gaps?
- [ ] **Null/undefined**: Are pointers/references checked before use? Nullable fields handled?
- [ ] **State machines**: Can the code reach an invalid state with concurrent operations?
- [ ] **Ordering assumptions**: Does code assume function A runs before B? What if order changes?

### Cryptography & Secrets

- [ ] **Hardcoded secrets**: API keys, passwords, encryption keys in source?
- [ ] **Weak crypto**: MD5/SHA1 for security? Homemade encryption? PRNG instead of CSPRNG?
- [ ] **Timing attacks**: Constant-time comparison for secrets? Or `==` which can leak via timing?

### Error Handling

- [ ] **Silent failures**: Does code swallow exceptions or errors without logging/retrying?
- [ ] **Incomplete cleanup**: Resources (files, sockets, locks) released if error occurs?
- [ ] **Fallback to insecure defaults**: Fail open? Accept self-signed certs on error?

### Deserialization & Unsafe Parsing

- [ ] **Untrusted serialized data**: Pickle, Java serialization, or similar — can deserialize untrusted data?
- [ ] **Unsafe parsing**: YAML/JSON loaded without validation? Could produce arbitrary objects?
- [ ] **Object injection**: Can attacker instantiate arbitrary classes via deserialization?

### Dataflow & Trust Boundaries

- [ ] **Privilege escalation**: Does code run at higher privilege? Can lower-privilege code reach it?
- [ ] **Implicit trust**: Code assumes internal system is trustworthy — but what if it's compromised?

### Performance & DoS

- [ ] **Unbounded loops**: Can an attacker cause infinite loops or excessive CPU?
- [ ] **Memory exhaustion**: Large allocations from user input without limits?
- [ ] **Regex/parsing**: Catastrophic backtracking in regex? Parser that hangs on edge cases?

## Example Red Flags

| Pattern | Risk | Question |
|---------|------|----------|
| `user_input.split(",")` → used in SQL | Injection | Is input validated/escaped? |
| `setTimeout(fn, user_delay)` | DoS | Can attacker set delay to 999999999? |
| `require(user_path)` | RCE | Can attacker load arbitrary modules? |
| `password == input` | Timing leak | Time taken varies by password? |
| `cache[key] = expensive_compute()` | Race | Two threads compute simultaneously? |

## Integration with Cleave

Automated tools like cleave catch systematic issues at scale, but manual review catches *semantic* issues:

- Cleave: "This code concatenates strings in an SQL query" ✓
- Manual: "Does this business logic actually need dynamic SQL, or could it use parameterized queries?" ✓

Run manual review first to train your eye, then use cleave to verify you didn't miss anything.

## Practice

Read through a suspect function and ask: "If I wanted to break this, where would I start?" Then apply the checklist above. The goal isn't perfect security—it's building intuition for where the seams are.
