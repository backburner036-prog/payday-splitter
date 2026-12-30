# Payday Splitter — Reactive Omni Buildathon

**Docs:** [FAQ](FAQ.md) · [AGENTS.md](AGENTS.md) · [CHANGELOG](CHANGELOG.md)


> **Set It and Forget It track.** Payday comes in, your money splits itself —
> no bot, no keeper, no app to open. A Reactive contract on Reactive Lasna
> watches for your payday on Unichain Sepolia and splits every deposit into
> **savings / bills / fun**, automatically, in seconds.

Built for the [Reactive Omni Buildathon](https://dorahacks.io/hackathon/reactive-omni-buildathon/detail)
(Nov 5 – **Dec 5, 2026, 20:00 UTC** / Dec 6, 03:00 WIB), $5,500 in REACT.

## The loop (60 seconds, zero infrastructure)

```
You (Unichain Sepolia)          Reactive Lasna (5318007)        PaydaySplitter (Unichain)
─────────────────────           ────────────────────────        ─────────────────────────
setPlan(savings, bills,
  fun, 50/30/20)
payday() 0.01 ETH ──►
  PaydayReceived event ─────►  PaydayReactive.react()
                               requests callback ─────►  splitPayday()
                                                         0.005 → savings
                                                         0.003 → bills
                                                         0.002 → fun
```

1. **Set a plan once** — three beneficiary addresses + shares (basis points,
   must sum to 10,000).
2. **On payday, deposit** — `payday()` escrows the ETH and emits
   `PaydayReceived(user, amount, timestamp)`.
3. **Reactive does the rest** — `PaydayReactive` (Lasna) is subscribed to
   that event; on `react()` it requests a cross-chain callback.
4. **The split lands on-chain** — the Reactive callback proxy calls
   `splitPayday()`, which pays the three beneficiaries. Dust below 0.001 ETH
   is ignored (on both sides), and integer-division remainder goes to fun.

## Contracts (deployed + verified live 29 Nov 2026)

| Contract | Chain | Address |
|---|---|---|
| `PaydaySplitter` | Unichain Sepolia (1301) | `0xf20756b8a3d7ffeb14f86e9f5aeb2fa2fb10363e` |
| `PaydayReactive` | Reactive Lasna (5318007) | `0x9d5b6a0f23203eca39be9756a536b05946cc792c` |

- Origin event topic0: `PaydayReceived(address,uint256,uint256)` →
  `0x026ea514fc5e4e223bbdaf9d66e602619ec85302d4740f05480dc01bb7eec65c`
- Callback proxy (Unichain Sepolia): `0x775c9B990ADe401060B78D0e98684eEf8d2466C1`
  (rotated Nov 2026 — the old `0x9299…` proxy no longer routes callbacks;
  contracts deployed against the old proxy fail with `NotCallbackProxy`)
- Callback gas limit: 500,000 (minimum is 100,000)

## Live demo — verified on-chain 29 Nov 2026

One payday of **0.01 ETH**, split **50/30/20** exactly (0.005 / 0.003 / 0.002
ETH), payday → callback in ~2 seconds. All receipts `status = 1`.

| Step | Tx hash |
|---|---|
| `setPlan` 50/30/20 | `0x38b74e5925396de2da236b56513b00d2e298c315a88b3bbbd5ca73c0c58b0b13` |
| `payday` 0.01 ETH (Unichain, block 69106258) | `0x0fb89e289422259fdc03267c1d6a9dfefeeadb058fb37aea7a418b0c2faeddee` |
| `react` (Lasna, block 9538801) | `0xd47231d9725f3f387707505488748535d8056afb6e4a9a9590bd6488b29eaf00` |
| callback `splitPayday` (Unichain, block 69106260) | `0x02880daafeffa4300a40d256ce7355c9e722d8e924b4562577d60f170de2cc9a` |

- Splitter: https://sepolia.uniscan.xyz/address/0xf20756b8a3d7ffeb14f86e9f5aeb2fa2fb10363e
- Reactive: https://lasna.reactscan.net/address/0x9d5b6a0f23203eca39be9756a536b05946cc792c
- After the split: `pending = 0`, `totalSplits = 1`, `totalSplit = 0.01 ETH`;
  bills `0xa454…DdF` = 0.003 ETH, fun `0xCD15…7cE` = 0.002 ETH.
- Callback fees are paid from reserves (`depositTo` on the proxy), not from
  the splitter's balance — see `script/deploy.sh`.

## Project layout

```
src/
  PaydaySplitter.sol   # origin + destination: plans, escrow, splitPayday
  PaydayReactive.sol   # reactive: subscribes to PaydayReceived, requests callbacks
test/
  PaydaySplitter.t.sol # 12 tests: plans, escrow, split math, auth, dust
  PaydayReactive.t.sol # 7 tests incl. mock system contract (etched at 0x8888...)
script/
  deploy.sh            # raw `cast send --create` deploys (forge script can't deploy reactive contracts)
  demo.sh              # full-loop demo driver, records every tx hash to demo-log.json
```

## Run the tests

```bash
forge test
# 19 tests pass
```

## Deploy (testnet)

`forge script` cannot deploy the reactive contract — its constructor calls the
system contract, which reverts in local simulation — so deployment uses raw
creation transactions (same pattern as Lambda's `DEPLOY_TESTNET.md`).

```bash
cp .env.example .env   # DEPLOYER_PK + DEPLOYER_ADDR, mode 600, never committed
# Fund the deployer first (see below), then:
bash script/deploy.sh
bash script/demo.sh 0.05
```

### Funding the deployer (all free, testnet-only)

1. **Sepolia ETH** — any Sepolia faucet (Alchemy / QuickNode / Google Cloud).
2. **lREACT** — send Sepolia ETH to the Reactive faucet
   `0x9b9BB25f1A81078C544C829c5EB7822d747Cf434` (1 ETH → 100 lREACT,
   max 5 ETH/tx), or call `request(address)` with 0.1 ETH. Fund the reactive
   contract with ~2 lREACT at deploy; top up later with a plain transfer.
3. **Unichain Sepolia ETH** — bridge Sepolia ETH via the Unichain bridge, or
   the Uniswap faucet. Needed for the splitter deploy, the callback-gas
   float (0.02 ETH), and demo paydays.

## Demo video

`docs/demo.mp4` (< 3 min) — screen recording of the full loop: plan → payday
→ reactive transaction on Lasna → callback split on Unichain Sepolia, with
balances before/after.

## Design notes

- **Why Unichain Sepolia for both legs?** Lasna routes callbacks to Sepolia,
  Base Sepolia and Unichain Sepolia; using one chain for origin + destination
  keeps the demo (and the judges' verification) to two explorers.
- **Auth, both directions.** `react()` is `onlySystem`; `splitPayday()` only
  accepts calls from the callback proxy, and only when the injected sender
  matches the `authorizedReactive` set by the owner after deploy (the
  chicken-and-egg is solved by deploying the splitter first, then the
  reactive contract, then wiring them with `setReactive`).
- **Never reverts on the hot path.** Unmatched logs and dust fall through in
  `react()` instead of reverting — a reverting `react()` is still billed.
- **Bounded work.** One callback per payday, fixed gas limit, no loops over
  users in the split path (`withdrawSurplus` is the only O(n) view and is
  owner-only, demo-scale).

## License

MIT

Docs: [Architecture](docs/ARCHITECTURE.md) · [FAQ](FAQ.md) · [AGENTS.md](AGENTS.md) · [CHANGELOG](CHANGELOG.md)

**Docs:** [Development guide](docs/DEVELOPMENT.md)

**Docs:** [Troubleshooting](docs/TROUBLESHOOTING.md)
