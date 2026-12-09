# ep030 · Cohere Transcribe 2 Nano: free offline speech-to-text (and why it failed on an Intel Mac)

Video: **Cohere Transcribe 2: Free Offline Speech-to-Text. My Mac Said No** — https://www.youtube.com/watch?v=0iPRjYExm6E (premieres 2026-12-10 17:00 UTC)
Channel: skill.md (https://www.youtube.com/channel/UCMQcMb_sp9gmMCYzhHRaS8g)

Everything we ran on camera, in order. Real runs on 2026-12-09.
Model: [`CohereLabs/cohere-transcribe-2.0-nano`](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) — 450M parameters, 14 languages, **Apache 2.0**, released 2026-12-07.

## Files
| File | What it is |
|---|---|
| `transcribe.py` | transcribe one file: `python transcribe.py <model> <audio> [verbatim|clean]` |
| `timestamps.py` | print the first 8 words with start/end times (10 ms resolution) |

## What went wrong #1: Intel Mac
On an Intel Mac (macOS 15.2, x86_64), the install from the model card fails:
```text
torch>=2.6.0 has no wheels with a matching platform tag (e.g., `macosx_15_0_x86_64`)
... your requirements are unsatisfiable.
hint: Wheels are available for `torch` (v2.15.0) on: manylinux_2_28_aarch64, manylinux_2_28_x86_64, macosx_14_0_arm64, win_amd64
```
The model needs transformers from its main branch, which needs PyTorch 2.6+, and PyTorch has no Intel Mac builds for those versions.
**Fix we used:** a Linux virtual machine on the same laptop (4 CPU cores, 3 GB RAM, no GPU). Docker (linux/amd64) works the same way. On Apple Silicon, Linux or Windows, install directly.

## Commands (Linux VM)
```bash
uv venv --python 3.11 && source .venv/bin/activate
uv pip install "transformers[torch,audio] @ git+https://github.com/huggingface/transformers"   # took 2 min 33 s
python -c "import torch, transformers; print(torch.__version__, transformers.__version__)"   # 2.15.0 / 5.28.0.dev0

# model: either the Hub id, or a local copy of the repo files
python transcribe.py CohereLabs/cohere-transcribe-2.0-nano bcn_weather.mp3 verbatim
python transcribe.py CohereLabs/cohere-transcribe-2.0-nano bcn_weather.mp3 clean
python timestamps.py CohereLabs/cohere-transcribe-2.0-nano bcn_weather.mp3
```
Test clip: `bcn_weather.mp3` from https://huggingface.co/datasets/hf-internal-testing/dummy-audio-samples (10 s).

## Real results
| Run | Output | Time (VM CPU) |
|---|---|---|
| verbatim, 10 s clip | `Yesterday it was, uh, 35 degrees in Barcelona, but today the temperature will go go down to minus, uh, 20 degrees.` | model load 2.8 s, transcript 13.0 s |
| clean, same clip | `Yesterday it was 35 degrees in Barcelona, but today the temperature will go down to minus 20 degrees.` | 12.9 s |
| our own 29 s voiceover | almost perfect; heard "feedback" as **"fe back"** once | 29.3 s |
| timestamps | `0.93s - 1.52s Yesterday`, `1.52s - 1.63s it`, … | — |

Licenses: model Apache 2.0 (Cohere); transformers Apache 2.0; PyTorch BSD-3. Scripts in this folder: MIT, like the rest of this repo.

The hands-on, show-every-step style of these tutorials is inspired by FreeAIVault (https://www.youtube.com/@FreeAIVaultTV).
