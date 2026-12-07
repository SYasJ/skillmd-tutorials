# ep027 · Is your Ollama server open to the internet? (quick check)

Video: **AI Math Proofs? A Mystery Sender Shared a 4.5 Million-Line Proof** — https://www.youtube.com/watch?v=07XNzx0IMP0 (premieres 2026-12-07 13:00 UTC, story 2: the LLM honeypot)
Channel: skill.md (https://www.youtube.com/channel/UCMQcMb_sp9gmMCYzhHRaS8g)

**Why:** Vectoral ran decoy Ollama, vLLM and LiteLLM servers with no password for four weeks (from late October 2026).
They logged 426,832 requests from 11,312 addresses, and the first malicious request came within five hours.
About 7.5% of requests hunted for secrets such as `.env` files, `.git` folders and cloud keys.
Source: https://vectoral.com/blog/llm-honeypot-network (Dec 5, 2026).

These are the commands shown on screen in the video. This is a news segment, not a recorded tutorial run.

## Files
| File | What it is |
|---|---|
| `check-ollama.sh` | prints where your local Ollama is listening, then (optionally) tests a public address you give it |

## Commands
```bash
# 1. Ollama's default: only this machine can reach it (docs.ollama.com/faq)
#    "Ollama binds 127.0.0.1 port 11434 by default."
OLLAMA_HOST=127.0.0.1:11434

# 2. This opens it to other devices. On a server, only do this behind a firewall or a proxy with a login.
OLLAMA_HOST=0.0.0.0:11434

# 3. Test from ANOTHER network (phone hotspot, a cloud shell). Replace YOUR_PUBLIC_IP.
curl -m 5 http://YOUR_PUBLIC_IP:11434/api/tags
#    JSON with your model list = anyone on the internet can use your server.
#    Timeout / connection refused = not reachable from that network.

# 4. See what your machine is listening on (macOS / Linux)
lsof -nP -iTCP:11434 -sTCP:LISTEN      # 127.0.0.1:11434 = local only · *:11434 = all interfaces
```

## If it is open
- Set `OLLAMA_HOST` back to `127.0.0.1:11434` and restart Ollama, or
- block port 11434 in your firewall / cloud security group, and
- if other machines need it, put it behind a reverse proxy that asks for a login (Ollama has no built-in authentication).

Licenses: Ollama is MIT-licensed (https://github.com/ollama/ollama). The script in this folder is MIT like the rest of this repo.

The hands-on, show-every-step style of these tutorials is inspired by FreeAIVault (https://www.youtube.com/@FreeAIVaultTV).
