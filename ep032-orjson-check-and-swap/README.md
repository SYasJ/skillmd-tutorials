# ep032: Find orjson in your Python project and swap it out

From the skill.md tutorial of Dec 13, 2026.

On Dec 10, 2026, Trail of Bits and OpenAI published three unpatched vulnerabilities in `orjson`
(https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/).
Per that post: 3.13.0, all of 3.12.x and 3.11.x, and releases back to at least 3.10.6 are affected,
there is no patched upstream release, and you should **not** downgrade as a fix.
Always check the post for the latest guidance.

Everything below was run for real in a Linux VM (Python 3.10, uv 0.13.9).

## 1. A test project (orjson comes in through langchain-core → langsmith)

```bash
uv init -q --python 3.10 my-app && cd my-app && uv add langchain-core
```

## 2. Why is orjson here?

```bash
uv tree --frozen --invert --package orjson
# orjson v3.13.0
# └── langsmith v0.14.17
#     └── langchain-core v1.7.7
#         └── my-app v0.1.0

uv pip show orjson | grep -E 'Name|Version|Required-by'     # or: python3 -m pip show orjson
```

## 3. Your own code

```bash
grep -rn orjson --include='*.py' --exclude-dir=.venv .
sed -i 's/^import orjson$/import meteorjson as orjson/' app.py     # macOS: sed -i ''
```

`meteorjson` is the Trail of Bits fork with the orjson 3.13 API (maintained through May 31, 2027, per the post).
The standard library `json` module is the other option. Aliased imports and `from orjson import ...` lines need a manual look.

## 4. The shim (redirects other packages' `import orjson`)

```bash
uv add 'meteorjson[orjson]'
uv pip show orjson      # still installed! the shim alone does not remove it
```

## 5. Exclude orjson, then sync

Add to `pyproject.toml` (see `pyproject.toml` in this folder):

```toml
[tool.uv]
exclude-dependencies = ["orjson"]
```

```bash
uv sync && uv pip show orjson     # "- orjson==3.13.0" then "Package(s) not found for: orjson"
```

## 6. Test it

```bash
uv run python app.py
uv run python -c 'import orjson; print(orjson.__file__)'    # path is inside meteorjson/
```

Trail of Bits notes the shim can fail if orjson is imported before the hook runs, if another import hook interferes,
or if a dependency relies on an incompatible API. Run your full test suite before shipping.
