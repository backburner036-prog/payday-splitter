# Architecture — payday-splitter

**Docs:** [FAQ](FAQ.md) · [AGENTS.md](AGENTS.md) · [CHANGELOG](CHANGELOG.md)

## Layout

Top-level entries: `.env.example`, `.github`, `.gitignore`, `.gitmodules`, `AGENTS.md`, `CHANGELOG.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `FAQ.md`, `README.md`, `SECURITY.md`, `docs`, `foundry.lock`, `foundry.toml`, `lib`, `script`, `src`, `test`.

Key files:

- `AGENTS.md`
- `CHANGELOG.md`
- `CODE_OF_CONDUCT.md`
- `CONTRIBUTING.md`
- `FAQ.md`
- `README.md`
- `SECURITY.md`
- `docs/SUBMISSION.md`
- `docs/build_slides.py`
- `docs/shoot_explorer.py`
- `docs/shots/shots.json`
- `lib/forge-std/CONTRIBUTING.md`
- `lib/forge-std/README.md`
- `lib/forge-std/RELEASE_CHECKLIST.md`
- `lib/forge-std/package.json`
- `lib/forge-std/scripts/vm.py`
- `lib/forge-std/test/fixtures/broadcast.log.json`
- `lib/forge-std/test/fixtures/test.json`

## Notes for contributors

- Keep changes small and covered by the existing CI smoke/test workflow.
- Never commit secrets, tokens, or personal data; use environment variables.
- Update `CHANGELOG.md` and the README Docs links when behaviour or layout changes.
- See `AGENTS.md` for agent-specific guardrails and `FAQ.md` for common questions.
