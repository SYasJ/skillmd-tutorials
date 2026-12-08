# ep028 · API key leak check with Gitleaks (and why deleting a key is not enough)

Video: **API Key Leak Check: Gitleaks Found My Deleted Key in Git History** — https://www.youtube.com/watch?v=pepRxvavnso (premieres 2026-12-08 17:00 UTC)
Channel: skill.md (https://www.youtube.com/channel/UCMQcMb_sp9gmMCYzhHRaS8g)

Everything below was run for real on a Mac (Intel, macOS) in a throwaway folder (`/tmp/gl`), with **Gitleaks 8.30.1**.
The token in the demo is **fake**: 36 random characters after `ghp_`. It matches GitHub's token format but opens nothing.

## Files
| File | What it is |
|---|---|
| `demo-setup.sh` | builds the safe test repo: one commit with a fake token, a second commit that "removes" it |
| `pre-commit` | a git hook that blocks any commit where Gitleaks finds a secret in the staged changes |

## Commands (in the order shown in the video)
```bash
# Step 1 · install (macOS Intel shown; pick your platform on the releases page, or: brew install gitleaks)
mkdir -p /tmp/gl && cd /tmp/gl
curl -LO https://github.com/gitleaks/gitleaks/releases/download/v8.30.1/gitleaks_8.30.1_darwin_x64.tar.gz
curl -LO https://github.com/gitleaks/gitleaks/releases/download/v8.30.1/gitleaks_8.30.1_checksums.txt
shasum -a 256 -c gitleaks_8.30.1_checksums.txt --ignore-missing     # -> gitleaks_8.30.1_darwin_x64.tar.gz: OK
tar -xzf gitleaks_8.30.1_darwin_x64.tar.gz gitleaks && ./gitleaks version   # -> 8.30.1

# Step 2 · the safe test repo (fake token)
zsh demo-setup.sh

# Step 3 · scan the git history
./gitleaks git demo -v            # finds RuleID github-pat in app.py line 3, exits with code 1

# What went wrong · the current file is clean, the history is not
./gitleaks dir demo/app.py -v     # -> no leaks found
./gitleaks git demo -v            # -> still finds the token in the first commit

# Step 4 · block the next leak
cp pre-commit demo/.git/hooks/pre-commit && chmod +x demo/.git/hooks/pre-commit
#   (the hook calls `gitleaks`, so put the binary on your PATH, or edit the path in the hook)

# Step 5 · keep the secret out of CI logs
./gitleaks git demo --redact -v   # Secret: REDACTED
```

## If a real key was ever committed
1. **Revoke or rotate it at the company that issued it.** GitHub's docs say this is the first step; once rotated, the old key is useless.
2. Rewriting history alone is not enough: copies can remain in other clones, forks and cached views
   (https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
3. Then add the pre-commit hook (or the pre-commit framework / GitHub Action from the Gitleaks README) so it doesn't happen again.

## Licenses
- Gitleaks: MIT — https://github.com/gitleaks/gitleaks
- The scripts in this folder: MIT (same as this repo).

The hands-on, show-every-step style of this series is inspired by FreeAIVault (https://www.youtube.com/@FreeAIVaultTV).
