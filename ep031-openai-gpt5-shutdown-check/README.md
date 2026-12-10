# ep031: Check your code for OpenAI models shutting down on Dec 11, 2026

From the skill.md Daily video of Dec 10, 2026.

OpenAI's API deprecations page (https://developers.openai.com/api/docs/deprecations) lists these models with a shutdown date of **Dec 11, 2026**, including their dated snapshots:

| Shutting down | Recommended replacement |
|---|---|
| `gpt-5`, `gpt-5-2025-08-07` | `gpt-6.2-sol` |
| `gpt-5-mini`, `gpt-5-mini-2025-08-07` | `gpt-6.1-terra` |
| `gpt-5-nano`, `gpt-5-nano-2025-08-07` | `gpt-6-luna` |
| `gpt-5-pro`, `gpt-5-pro-2025-10-06` | `gpt-6.2-sol` with `reasoning.mode: pro` (Responses API) |
| `o3`, `o3-2025-04-16` | `gpt-6.2-sol` |
| `o3-pro`, `o3-pro-2025-06-10` | `gpt-6.2-sol` with `reasoning.mode: pro` (Responses API) |

Always check the official page before you change anything.

## The one-line check (macOS and Linux)

Run it in your project folder:

```bash
grep -rnE --exclude-dir={.git,node_modules,.venv} \
  '(^|[^a-z0-9.-])(gpt-5(-mini|-nano|-pro)?|o3(-pro)?)(-[0-9]{4}-[0-9]{2}-[0-9]{2})?([^a-z0-9.-]|$)' .
```

- It searches every file, including `.env` and config files.
- It matches `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro`, `o3`, `o3-pro` and their dated snapshots.
- It does not match newer names like `gpt-5.1` or `gpt-6.2-sol`.
- No output means none of these names are hard-coded in that folder.

Or run the script: `bash check-models.sh /path/to/project`

Model names can also live outside your code (a database, a dashboard setting, environment variables on a server), so check those too.
