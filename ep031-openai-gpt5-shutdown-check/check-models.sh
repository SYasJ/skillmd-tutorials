#!/usr/bin/env bash
# Finds OpenAI model names that shut down in the API on 2026-12-11.
dir="${1:-.}"
pat='(^|[^a-z0-9.-])(gpt-5(-mini|-nano|-pro)?|o3(-pro)?)(-[0-9]{4}-[0-9]{2}-[0-9]{2})?([^a-z0-9.-]|$)'
if grep -rnE --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.venv "$pat" "$dir"; then
  echo; echo "Found model names that shut down on Dec 11, 2026. Replace and test them."
else
  echo "None found in $dir."
fi
