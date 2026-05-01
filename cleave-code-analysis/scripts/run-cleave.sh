#!/bin/bash
set -euo pipefail

# run-cleave.sh — Helper to invoke cleave with binary check and defaults
# Usage: run-cleave.sh [--threshold {baseline|potential|likely|hostile}] [--branch] [path ...]

THRESHOLD="potential"
MODE="full"
PATHS=(".")

# Parse arguments
while [[ $# -gt 0 ]]; do
  case "$1" in
    --threshold)
      THRESHOLD="$2"
      shift 2
      ;;
    --branch)
      MODE="branch"
      shift
      ;;
    *)
      PATHS=("$@")
      break
      ;;
  esac
done

# Validate threshold
case "$THRESHOLD" in
  baseline|potential|likely|hostile) ;;
  *)
    echo "Error: Invalid threshold '$THRESHOLD'. Must be: baseline, potential, likely, or hostile" >&2
    exit 1
    ;;
esac

# Check if cleave is installed
if ! command -v cleave &> /dev/null; then
  echo "Error: cleave not found in PATH" >&2
  echo ""
  echo "Install cleave using one of:" >&2
  echo "  1. Homebrew:  brew tap atomdrift/tap https://codeberg.org/atomdrift/homebrew-tap.git" >&2
  echo "              brew install atomdrift/tap/cleave" >&2
  echo "  2. From source: git clone https://codeberg.org/atomdrift/cleave" >&2
  echo "                cd cleave && make install" >&2
  echo "  3. Releases: https://codeberg.org/atomdrift/cleave/releases" >&2
  exit 1
fi

# Validate we have paths to analyze
if [[ ${#PATHS[@]} -eq 0 ]]; then
  PATHS=(".")
fi

# Validate paths exist
for path in "${PATHS[@]}"; do
  if [[ ! -e "$path" ]]; then
    echo "Error: Path not found: $path" >&2
    exit 1
  fi
done

# Run cleave
echo "Running cleave (threshold: $THRESHOLD, mode: $MODE)..." >&2
cleave --format jsonl --min-crit "$THRESHOLD" "${PATHS[@]}"
