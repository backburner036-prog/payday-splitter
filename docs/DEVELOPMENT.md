# Development — payday-splitter

Payday Splitter — Reactive Omni Buildathon (Set It and Forget It): payday in, savings/bills/fun split out automatically via Reactive Network

## Repository layout

Top-level entries in this repository:

- `.env.example`
- `.github`
- `.gitignore`
- `.gitmodules`
- `AGENTS.md`
- `CHANGELOG.md`
- `CODE_OF_CONDUCT.md`
- `CONTRIBUTING.md`
- `FAQ.md`
- `README.md`
- `SECURITY.md`
- `docs`
- `foundry.lock`
- `foundry.toml`
- `lib`
- `script`
- `src`
- `test`
- `tests`

## Stack

- Python sources present

## Checks

CI runs the following commands (taken from the workflow files in this repo):

```bash
python3 tests/smoke.py
```

Run the same checks locally before pushing. A pull request should only be merged when CI is green.

## Documentation

- [README](../README.md)
- [Architecture](ARCHITECTURE.md)
- [FAQ](../FAQ.md)
- [Agent guide](../AGENTS.md)
- [Changelog](../CHANGELOG.md)

## Safety

- Never commit secrets, tokens, private keys, or `.env` files.
- Keep changes small and describe how they were verified in the pull request.
