# ep033: uv for Python — init, add, run, Python versions, lock, uvx

From the skill.md tutorial of Dec 15, 2026. Every command below was run for real (uv 0.13.9, Linux VM).
Docs: https://docs.astral.sh/uv/

```bash
uv --version                       # uv 0.13.9
uv init weather-app && cd weather-app   # pyproject.toml, .python-version, README, git repo, src/ package
uv add requests rich               # creates .venv automatically, updates pyproject.toml, writes uv.lock
uv run main.py                     # no activate step
uv tree --depth 1
uv python list --only-installed
uv python install 3.12             # may warn that ~/.local/bin is not on PATH (only matters outside uv)
uv python pin 3.12 && uv run python --version
grep -c '^\[\[package\]\]' uv.lock # how many packages are locked
rm -rf .venv && uv sync            # rebuild the environment from uv.lock (fast when packages are cached)
uvx ruff check main.py             # run a tool without adding it to the project
```

`main.py`, `pyproject.toml`, `uv.lock` and `.python-version` in this folder are the files from the run.
Commit `uv.lock` so everyone gets the same versions.
