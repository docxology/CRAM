# Verification record — CRAM

## Local commands

From the repository root, run `./run.sh` or its equivalent below. Both use
the locked project environment, including the dev group, without shell
activation. The full suite needs the GPU and prepared datasets described
in [REPRODUCING.md](../REPRODUCING.md).

```bash
uv run --locked python -m pytest -q
```

## Expectations

- Run the commands above on the exact commit under review.
- Record exact commands and results in PR descriptions and [CHANGELOG.md](../CHANGELOG.md).
- Keep documentation links valid and release metadata consistent across `pyproject.toml`/`package.json`, `CITATION.cff`, `CHANGELOG.md` and `codemeta.json`.
