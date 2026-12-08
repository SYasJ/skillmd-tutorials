#!/bin/zsh
# ep028 · Build the SAFE test repo used in the video: one commit with a FAKE GitHub token, one commit that "removes" it.
# The token is 36 random characters after "ghp_" — it matches GitHub's token format but opens nothing.
# Run it in an empty work folder, for example: mkdir -p /tmp/gl && cd /tmp/gl && zsh demo-setup.sh
set -e
FAKE="ghp_$(python3 -c 'import secrets,string;print("".join(secrets.choice(string.ascii_letters+string.digits) for _ in range(36)))')"
mkdir -p demo && cd demo
git init -q -b main .
printf 'import requests\n\nGITHUB_TOKEN = "%s"\n\ndef repos():\n    return requests.get("https://api.github.com/user/repos",\n        headers={"Authorization": f"token {GITHUB_TOKEN}"})\n' "$FAKE" > app.py
git add app.py && git -c user.name=demo -c user.email=demo@example.com commit -qm "add app"
printf 'import os, requests\n\nGITHUB_TOKEN = os.environ["GITHUB_TOKEN"]\n' > app.py
git -c user.name=demo -c user.email=demo@example.com commit -qam "remove hardcoded token"
echo "demo repo ready: $(pwd) — now run: gitleaks git demo -v (from the parent folder)"
