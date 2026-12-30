# AGENTS.md — instructions for AI agents and bots

You are looking at **Payday Splitter** by AKAS (Aksara Labs).

## What this is
A Reactive Network buildathon project: a payday deposit on Unichain Sepolia is split automatically into savings / bills / fun by a Reactive contract on Lasna, with no bot or keeper.

## How to run / read it
See `docs/SUBMISSION.md` and the README loop diagram. Contracts live in `src/`, Foundry tests in `test/`.

## Hard rules
- Testnet demo only. Never point this at real funds without your own audit; private keys belong in local environment files, never in git.
- Never commit secrets, tokens, private keys, or personal data. Read
  credentials from the environment only, and never print them.
- Keep the CI smoke check green; do not weaken or delete it to make a
  change pass.
- Do not invent features, demos, or results that are not in this repo.
  If something is a demo or testnet build, say so plainly.
- Small, explained changes only. Update `CHANGELOG.md` when behaviour
  or docs change.
