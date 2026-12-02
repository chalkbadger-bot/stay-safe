#!/bin/sh
# Copies the Claude Code docs pages that harnesses/claude-code.md cites, at the
# pinned commit, into hunt/claude-code-docs-cd01e4e/docs/. Run it from the repo
# root on a machine that can reach GitHub; the hunt environment cannot.
set -eu
COMMIT=cd01e4e53ddb17ef5416871c94d76fad1ad130f1
BASE="https://raw.githubusercontent.com/pleaseai/claude-code-docs/$COMMIT"
OUT=hunt/claude-code-docs-cd01e4e
mkdir -p "$OUT/docs"
# Cited by harnesses/claude-code.md:
CITED="amazon-bedrock claude-projects cloud-environments corporate-launcher desktop hooks permission-modes permissions sandboxing settings-reference settings statusline"
# Not cited, but needed for the file-layer and interaction hypotheses:
EXTRA="server-managed-settings sub-agents mcp skills iam memory cli-reference hooks-guide"
for page in $CITED $EXTRA; do
  if curl -fsSL "$BASE/docs/$page.md" -o "$OUT/docs/$page.md"; then
    echo "copied $page"
  else
    rm -f "$OUT/docs/$page.md"
    echo "missing $page (not in the mirror at $COMMIT)"
  fi
done
for file in LICENSE LICENSE.md README.md; do
  curl -fsSL "$BASE/$file" -o "$OUT/upstream-$file" 2>/dev/null && echo "copied $file" || rm -f "$OUT/upstream-$file"
done
