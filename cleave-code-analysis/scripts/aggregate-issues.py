#!/usr/bin/env python3
"""
aggregate-issues.py — Parse cleave JSONL findings and categorize for human review.

Usage:
  cat cleave-output.jsonl | python3 aggregate-issues.py
  cleave --format jsonl ... | python3 aggregate-issues.py
"""

import json
import sys
from collections import defaultdict
from typing import Dict, List, Any

def categorize_issue(metric: str) -> str:
    """Map cleave metrics to categories."""
    security_keywords = ["credential", "secret", "key", "password", "hardcoded", "injection", "unsafe", "crypto", "hash"]
    logic_keywords = ["race", "null", "bounds", "overflow", "leak", "deref", "condition", "check"]
    quality_keywords = ["dead", "unused", "style", "complexity", "anti"]

    metric_lower = metric.lower()

    for keyword in security_keywords:
        if keyword in metric_lower:
            return "Security"
    for keyword in logic_keywords:
        if keyword in metric_lower:
            return "Logic"
    for keyword in quality_keywords:
        if keyword in metric_lower:
            return "Quality"

    return "Other"

def severity_order(sev: str) -> int:
    """Map severity to sortable value (higher = more severe)."""
    order = {"baseline": 0, "potential": 1, "likely": 2, "hostile": 3}
    return order.get(sev, 0)

def main():
    findings = []
    errors = []

    # Parse JSONL from stdin
    for line_num, line in enumerate(sys.stdin, 1):
        line = line.strip()
        if not line:
            continue

        try:
            issue = json.loads(line)
            findings.append(issue)
        except json.JSONDecodeError as e:
            errors.append(f"Line {line_num}: {e}")

    if errors:
        print("# Parse Errors\n", file=sys.stderr)
        for err in errors[:5]:  # Show first 5 errors
            print(f"- {err}", file=sys.stderr)
        if len(errors) > 5:
            print(f"- ... and {len(errors) - 5} more", file=sys.stderr)

    if not findings:
        print("No findings to process.")
        return 0

    # Group by category and file
    by_category: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    by_file: Dict[str, List[Dict[str, Any]]] = defaultdict(list)

    for issue in findings:
        category = categorize_issue(issue.get("metric", "unknown"))
        by_category[category].append(issue)
        by_file[issue.get("file", "unknown")].append(issue)

    # Sort by severity within each category
    for category in by_category:
        by_category[category].sort(key=lambda x: -severity_order(x.get("severity", "baseline")))

    # Count by severity
    severity_count = defaultdict(int)
    for issue in findings:
        severity_count[issue.get("severity", "baseline")] += 1

    # Print summary
    print("# Cleave Analysis Summary\n")
    print(f"**Total findings**: {len(findings)}\n")

    if severity_count["hostile"]:
        print(f"- 🔴 CRITICAL (hostile): {severity_count['hostile']}")
    if severity_count["likely"]:
        print(f"- 🟠 HIGH (likely): {severity_count['likely']}")
    if severity_count["potential"]:
        print(f"- 🟡 MEDIUM (potential): {severity_count['potential']}")
    if severity_count["baseline"]:
        print(f"- 🟢 LOW (baseline): {severity_count['baseline']}")

    print("\n## Issues by Category\n")

    # Print by category
    for category in ["Security", "Logic", "Quality", "Other"]:
        if category not in by_category or not by_category[category]:
            continue

        issues = by_category[category]
        print(f"### {category} ({len(issues)} issues)\n")

        # Group by file within category
        files_in_category = defaultdict(list)
        for issue in issues:
            files_in_category[issue.get("file", "unknown")].append(issue)

        for file_path in sorted(files_in_category.keys()):
            file_issues = files_in_category[file_path]
            print(f"#### {file_path} ({len(file_issues)} issues)\n")

            for issue in file_issues:
                metric = issue.get("metric", "unknown")
                line = issue.get("line", "?")
                severity = issue.get("severity", "baseline").upper()
                description = issue.get("description", "")

                # Severity emoji
                severity_emoji = {"BASELINE": "🟢", "POTENTIAL": "🟡", "LIKELY": "🟠", "HOSTILE": "🔴"}.get(severity, "⚪")

                print(f"- **{severity_emoji} {severity}** ({metric}) @ line {line}")
                print(f"  {description}\n")

        print()

    # Files with most issues
    print("## Files with Most Issues\n")
    sorted_files = sorted(by_file.items(), key=lambda x: -len(x[1]))
    for file_path, issues in sorted_files[:10]:
        print(f"- {file_path}: {len(issues)} issues")

    if len(sorted_files) > 10:
        print(f"- ... and {len(sorted_files) - 10} more files")

    print("\n---\n")
    print("Pass this summary to the cleave-issue-aggregator agent for prioritized fix recommendations.")

    return 0

if __name__ == "__main__":
    sys.exit(main())
