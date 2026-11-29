# Submission Packet — Reactive Omni Buildathon (FINAL)

Track: **Set It and Forget It** · Project: **Payday Splitter**
Deadline (planning assumption, verified): **5 Dec 2026 20:00 UTC = 6 Dec 03:00 WIB**
Target submit: **3 Des 2026 23:59 WIB**
Event page: https://dorahacks.io/hackathon/reactive-omni-buildathon/detail

## Checklist (DoraHacks submit form)

- [x] Public repo: https://github.com/backburner036-prog/payday-splitter
- [x] Deployed contract addresses (deployed + verified live 29 Nov 2026)
  - PaydaySplitter (Unichain Sepolia 1301): `0xf20756b8a3d7ffeb14f86e9f5aeb2fa2fb10363e`
  - PaydayReactive (Reactive Lasna 5318007): `0x9d5b6a0f23203eca39be9756a536b05946cc792c`
- [x] Tx hashes, full loop (0.01 ETH payday, split 50/30/20 exact, ~2 s)
  - `plan_tx` (setPlan 50/30/20): `0x38b74e5925396de2da236b56513b00d2e298c315a88b3bbbd5ca73c0c58b0b13`
  - `payday_tx` (origin event, Unichain block 69106258): `0x0fb89e289422259fdc03267c1d6a9dfefeeadb058fb37aea7a418b0c2faeddee`
  - reactive tx on Lasna (react, block 9538801): `0xd47231d9725f3f387707505488748535d8056afb6e4a9a9590bd6488b29eaf00`
  - `callback_split_tx` (PaydaySplit event, Unichain block 69106260): `0x02880daafeffa4300a40d256ce7355c9e722d8e924b4562577d60f170de2cc9a`
- [x] Demo video < 3 min: `docs/demo.mp4` (171 detik / 2:51, 1280×720, 1,69 MB, SHA-256 `dbf7474e9f96d47ee87aacb369a90231e8a702d34d665cd402a1dcac7c8ca5a4`, 6/6 shot, screenshot explorer asli)

## Live demo — proof (verified on-chain 29 Nov 2026, independently re-checked by the coordinator with `cast`)

- Splitter: https://sepolia.uniscan.xyz/address/0xf20756b8a3d7ffeb14f86e9f5aeb2fa2fb10363e
- Reactive: https://lasna.reactscan.net/address/0x9d5b6a0f23203eca39be9756a536b05946cc792c
- Payday tx: https://sepolia.uniscan.xyz/tx/0x0fb89e289422259fdc03267c1d6a9dfefeeadb058fb37aea7a418b0c2faeddee
- React tx: https://lasna.reactscan.net/tx/0xd47231d9725f3f387707505488748535d8056afb6e4a9a9590bd6488b29eaf00
- Callback tx: https://sepolia.uniscan.xyz/tx/0x02880daafeffa4300a40d256ce7355c9e722d8e924b4562577d60f170de2cc9a
- Result: 0.01 ETH → savings 0.005 / bills 0.003 / fun 0.002 ETH; `pending = 0`, `totalSplits = 1`, `totalSplit = 0.01 ETH`. All receipts status `1`.
- `forge test`: 19/19 pass (12 PaydaySplitter + 7 PaydayReactive), Foundry 1.10.0.
- Note: the first deploy (v1) failed at the callback because the Unichain Sepolia callback proxy rotated after 23 Nov (old `0x9299…` → new `0x775c9B990ADe401060B78D0e98684eEf8d2466C1`); contracts were redeployed against the new proxy (v2 above). Full write-up: `FASE2-DEPLOY-REPORT.md` in the coordinator workspace.

## Funding (DONE — no longer a blocker)

Deployer (fresh, testnet-only, this hackathon only):
`0x280393dAEEB01D61996c5AaAeFF2287c29eefFc8` — funded 0.149 Sepolia ETH
(Google Cloud faucet drips 27 + 28 + 29 Nov + Remix transfer; all free, no KYC).
Old deployer `0xB3D3F5De669E6a1d5bF64C111F8f99B4D0527edB` is NEVER used — its key is lost.
Spent: bridge 0.08 + 0.014 ETH to Unichain Sepolia, lREACT faucet 0.05 + 0.003 ETH;
deployer left: Sepolia ~0.0019 ETH, Unichain ~0.014 ETH, Lasna ~1.35 lREACT.

Reproduce:
```bash
cd ~/workspace/reactive-omni/payday-splitter
bash script/deploy.sh   # deploys + wires + funds; writes deployments.json
bash script/demo.sh 0.01  # full loop; writes demo-log.json
# record docs/demo.mp4 (shot list below), fill this packet, submit on DoraHacks
```

## Demo video — shot list (< 3 min)

1. (0:00–0:20) Title card + one-line pitch; repo link on screen.
2. (0:20–0:50) `setPlan` + `payday()` in terminal (cast send), show payday tx
   hash; Unichain Sepolia explorer showing `PaydayReceived` event.
3. (0:50–1:40) Lasna explorer (https://lasna.reactscan.net) — reactive
   contract, `react()` tx, `SplitRequested` event; `splitsRequested = 1`.
4. (1:40–2:30) Unichain explorer — callback `splitPayday` tx, `PaydaySplit`
   event; beneficiary balances before/after (50/30/20).
5. (2:30–2:55) Code walk-through (30 s): `react()` → `requestCallbackV_1_0`
   → `splitPayday()` auth; tests `forge test` 19/19.
6. (2:55–3:00) End card: repo + contract addresses + track.

Recording: headless Chromium screenshots of the two explorers + terminal
captures, assembled with ffmpeg (no voiceover needed; captions on screen).

## KYC/R9 status (for the record — NOT a blocker)

Perintah IDR 23 Nov 09:47 WIB: jeda dicabut, eksekusi lanjut; pertanyaan
verdict R9 (apakah klausul template DoraHacks mengatur event ini) tidak lagi
jadi blocker. Status klausul, dicatat di sini:
- Halaman event + DoraHacks ToS (9 Okt 2023): TIDAK ada klausul KYC.
- Template T&C organizer dashboard DoraHacks: klausul "4. Prize distribution
  is subject to KYC/AML review and sponsor approval where applicable."
  (URL mengandung `$demo` — template/demo, bukan T&C spesifik event ini).
- Bila menang dan payout menuntut dokumen identitas, keputusan milik IDR;
  lane TIDAK PERNAH mengisi/mengirim dokumen identitas atau form pajak.
