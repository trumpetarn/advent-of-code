#!/usr/bin/env bash
# PreToolUse hook for Bash: block shell access to puzzle inputs, solutions and adventofcode.com.
# See AGENTS.md for the policy this enforces.
cmd=$(jq -r '.tool_input.command // ""')

if grep -Eqi 'adventofcode\.com|inputs/|\.in([^a-z0-9]|$)|\.example|(^|[^0-9])20[0-9]{2}/' <<<"$cmd"; then
  echo "Blocked by repo policy (AGENTS.md): agents may not access puzzle inputs, solutions (20XX/) or adventofcode.com." >&2
  exit 2
fi
exit 0
