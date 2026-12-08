# ep029 · Claude Code: see, quiet or turn off Claude-drafted feedback reports

Video: **Claude Code Settings: Turn Off the Bug Reports Drafted From Your Chat** — https://www.youtube.com/watch?v=KEdkIpjf8ZM (premieres 2026-12-08 13:00 UTC, story 1)
Channel: skill.md (https://www.youtube.com/channel/UCMQcMb_sp9gmMCYzhHRaS8g)

**What it is:** Claude Code (v2.1.238 or later) has a `SendFeedback` tool. When a tool keeps failing, Claude can't help, or you point out a mistake, Claude drafts a feedback report about Claude Code and saves it on your machine under `~/.claude/feedback/drafts/`. Nothing reaches Anthropic until you choose to send it.
A Hacker News post on 2026-12-06, "Claude now burns your own tokens preparing bug reports for Anthropic", made the feature widely known.
Source for every setting below: https://code.claude.com/docs/en/tools-reference (section "SendFeedback tool behavior").

These are the settings shown on screen in the video. This is a news segment, not a recorded tutorial run.

## Commands
```text
# 1. Turn it off (persistent): inside Claude Code
/config            → set "Claude-drafted feedback" to off   (writes the feedbackDrafts setting)

# 2. Turn it off for one session
CLAUDE_CODE_SEND_FEEDBACK=0 claude

# 3. Keep drafting, but no cards (only a count in the prompt footer) — in your settings.json
"feedbackDrafts": "quiet"

# 4. See every queued draft (review, edit, send "report only", or discard)
/feedback
```

## Facts from the docs
- Card keys: `1` review · `2` twice to send as written · `0` dismiss (a dismissed draft stays in the queue).
- At most three cards per session by default; the queue holds 10 drafts across sessions (the oldest is deleted when an eleventh arrives); drafts expire after 30 days.
- Sending from the card doesn't include the transcript. From the review screen you can send "report only" or include the conversation.
- Not included in `-p` runs, Agent SDK sessions, cloud sessions, Bedrock / Agent Platform / Foundry, or when `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is set.

The hands-on, show-every-step style of these tutorials is inspired by FreeAIVault (https://www.youtube.com/@FreeAIVaultTV).
