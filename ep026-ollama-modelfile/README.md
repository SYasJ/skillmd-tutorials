# ep026 · Ollama Modelfile: build a custom model (and fix the context length)

Video: **Ollama Modelfile Tutorial: It Silently Skipped 84% of My Prompt** — https://www.youtube.com/watch?v=6qKcAVXFyXU (premieres 2026-11-24 17:00 UTC)
Channel: skill.md (https://www.youtube.com/channel/UCMQcMb_sp9gmMCYzhHRaS8g)

Everything we ran on camera, in order. Real runs on an Intel Mac, CPU only, Ollama 0.30.11, Monday 2026-11-23.
Base model: `qwen3:1.7b-q4_K_M` (Apache-2.0). Imported model: `ggml-org/Qwen3-0.6B-GGUF` → `Qwen3-0.6B-Q4_0.gguf` (Apache-2.0).

## Files
| File | What it is |
|---|---|
| `Modelfile.v1` | first Modelfile: FROM + SYSTEM + temperature |
| `Modelfile.v2` | v1 + `/no_think` (did NOT stop thinking) + two MESSAGE example pairs |
| `Modelfile.think` | `PARAMETER think false` → `Error: unknown parameter 'think'` |
| `Modelfile.reader` | `PARAMETER num_ctx 16384` (the context-length fix) |
| `Modelfile.gguf` | v2 with `FROM ./Qwen3-0.6B-Q4_0.gguf` |
| `sample.diff` | the git diff we piped in (retry loop + timeout) |
| `long-log.txt` + `make_long_log.py` | 352 log lines, codename on line 1, question at the end (12,978 tokens for Qwen3) |
| `api.sh` | the same request through the Ollama API with `"think": false` (needs jq) |
| `dl.sh` | download the GGUF + print its SHA-256 |

## Commands
```bash
mkdir -p /tmp/ollama-modelfile && cd /tmp/ollama-modelfile   # copy this folder's files here
ollama pull qwen3:1.7b-q4_K_M

# 01 look inside
ollama show qwen3:1.7b-q4_K_M
ollama show qwen3:1.7b-q4_K_M --modelfile | head -40

# 02 create + 03 run
cp Modelfile.v1 Modelfile
ollama create commit-buddy -f Modelfile          # 5 s: "using existing layer" (weights are reused)
cat sample.diff | ollama run commit-buddy        # thinking on: 40 s for one line
ollama create commit-buddy-test -f Modelfile.think   # Error: unknown parameter 'think'
cat sample.diff | ollama run commit-buddy --think=false   # 6.3 s

# 04 MESSAGE examples
cp Modelfile.v2 Modelfile && ollama create commit-buddy -f Modelfile
cat sample.diff | ollama run commit-buddy --think=false
zsh api.sh

# 05 context length
cat long-log.txt | ollama run qwen3:1.7b-q4_K_M --think=false --verbose; ollama ps
#   -> "Travis" (wrong), prompt eval count 2050, CONTEXT 4096
ollama create log-reader -f Modelfile.reader
cat long-log.txt | ollama run log-reader --think=false --verbose; ollama ps
#   -> "BLUE HERON", prompt eval count 12978, 5 min 20 s on our CPU, 3.4 GB

# 06 import a GGUF
zsh dl.sh      # 409 MB; compare the SHA-256 with the one on the Hugging Face file page
ollama create commit-buddy-tiny -f Modelfile.gguf
cat sample.diff | ollama run commit-buddy-tiny --think=false --verbose

# cleanup
ollama rm commit-buddy commit-buddy-tiny log-reader
rm -rf /tmp/ollama-modelfile
```

## Results we got
| Run | Result |
|---|---|
| v1, thinking on | 39.9 s, ~387 words of thinking, said a 25-char line was "20 characters"; answer `feat: add retry mechanism` |
| v1, `--think=false` | 6.3 s, `feat: added retry mechanism for weather API` (past tense) |
| v2 with `/no_think` in SYSTEM | still thought (25 s) |
| v2 + MESSAGE, `--think=false` | 6.3 s, `feat: add weather forecast with retry mechanism` |
| default context | `Travis` (wrong), read 2,050 of 12,978 tokens, 25.5 s, ollama ps CONTEXT 4096 / 1.9 GB |
| `num_ctx 16384` | `BLUE HERON`, read 12,978 tokens, 5 min 20 s, 3.4 GB |
| 0.6B GGUF | 3.6 s, 43.68 tok/s, `feat: add timeout to get_forecast() call in weather.py` (missed the retry loop) |

Note: Ollama's Modelfile reference lists `num_ctx` default 2048; the context-length page says under 24 GiB VRAM → 4k. Check `ollama ps` on your machine.

## Licenses
Ollama: MIT · Qwen3 models: Apache-2.0 · our files here: MIT (repo license).

Docs: https://docs.ollama.com/modelfile · https://docs.ollama.com/context-length

The hands-on, show-every-step style of this series is inspired by FreeAIVault (https://www.youtube.com/@FreeAIVaultTV).
