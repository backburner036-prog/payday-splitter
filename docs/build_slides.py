"""Bangun slide PNG 1280x720 untuk video demo Payday Splitter (Reactive Omni).
Semua angka/alamat/hash = data on-chain asli, terverifikasi 29 Nov 2026
(cast call live + screenshot explorer + demo-log.json).
"""
import os
from PIL import Image, ImageDraw, ImageFont

DOCS = "/home/hatch/workspace/reactive-omni/payday-splitter/docs"
SHOTS = os.path.join(DOCS, "shots")
SLIDES = os.path.join(SHOTS, "slides")
os.makedirs(SLIDES, exist_ok=True)

W, H = 1280, 720
BG = (11, 18, 32)        # dark navy
CARD = (17, 28, 48)
PINK = (255, 0, 122)     # Unichain
CYAN = (0, 210, 255)     # Reactive
GREEN = (46, 204, 113)
WHITE = (240, 244, 248)
MUTED = (160, 175, 195)
YELLOW = (255, 200, 60)

F_TITLE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_BODY = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def base():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 6], fill=PINK)
    d.rectangle([0, H - 6, W, H], fill=PINK)
    return img, d

def title_block(d, kicker, title, y=150, tsize=64):
    d.text((80, 60), kicker, font=font(F_MONO, 26), fill=CYAN)
    d.text((80, y), title, font=font(F_TITLE, tsize), fill=WHITE)

def footer(d, text):
    d.text((80, H - 56), text, font=font(F_MONO, 20), fill=MUTED)

def save(img, name):
    img.save(os.path.join(SLIDES, name))
    print("slide:", name)

# ---------------------------------------------------------------- 1. TITLE (18s)
img, d = base()
d.text((80, 90), "REACTIVE OMNI BUILDATHON  ·  TRACK: SET IT AND FORGET IT",
       font=font(F_MONO, 24), fill=CYAN)
d.text((80, 190), "PAYDAY", font=font(F_TITLE, 110), fill=WHITE)
d.text((80, 310), "SPLITTER", font=font(F_TITLE, 110), fill=PINK)
d.text((80, 450), "Set it and forget it — payday splits itself.",
       font=font(F_BODY, 34), fill=WHITE)
d.text((80, 510), "One payday in. Three buckets out. No clicks, no cron, no keeper.",
       font=font(F_BODY, 28), fill=MUTED)
d.text((80, 600), "github.com/backburner036-prog/payday-splitter",
       font=font(F_MONO, 24), fill=YELLOW)
save(img, "01-title.png")

# ---------------------------------------------------------------- 2. TERMINAL — live cast state (14s)
img, d = base()
d.rectangle([60, 60, 1220, 660], fill=(8, 12, 20), outline=(40, 60, 90), width=2)
x, y = 90, 90
d.text((x, y), "$  cast call PaydaySplitter  totalSplits()  --rpc-url sepolia.unichain.org",
       font=font(F_MONO, 22), fill=MUTED); y += 40
d.text((x, y), "1", font=font(F_MONO, 26), fill=GREEN); y += 52
d.text((x, y), "$  cast call PaydaySplitter  totalSplit()  pending(user)  totalPaydays()",
       font=font(F_MONO, 22), fill=MUTED); y += 40
d.text((x, y), "0.01 ETH    0    1", font=font(F_MONO, 26), fill=GREEN); y += 52
d.text((x, y), "$  cast call PaydayReactive  splitsRequested()  --rpc-url lasna-rpc.rnk.dev",
       font=font(F_MONO, 22), fill=MUTED); y += 40
d.text((x, y), "1", font=font(F_MONO, 26), fill=GREEN); y += 52
d.text((x, y), "$  cast call PaydaySplitter  plans(user)   # savings / bills / fun",
       font=font(F_MONO, 22), fill=MUTED); y += 40
d.text((x, y), "5000  3000  2000   (50 / 30 / 20)", font=font(F_MONO, 26), fill=GREEN); y += 56
d.text((x, y), "LIVE ON-CHAIN STATE  ·  read-only cast call  ·  29 Nov 2026",
       font=font(F_MONO, 22), fill=YELLOW)
save(img, "02-terminal.png")

# ---------------------------------------------------------------- caption helper for explorer shots
def captioned(src, dst, lines):
    img = Image.open(os.path.join(SHOTS, src)).convert("RGB")
    img = img.resize((W, H))
    d = ImageDraw.Draw(img, "RGBA")
    bar_h = 30 + 30 * len(lines)
    d.rectangle([0, H - bar_h, W, H], fill=(5, 8, 16, 225))
    y = H - bar_h + 12
    for text, color in lines:
        d.text((24, y), text, font=font(F_MONO, 22), fill=color)
        y += 30
    img.save(os.path.join(SLIDES, dst))
    print("slide:", dst)

captioned("unichain-payday-tx.png", "03-payday-tx.png", [
    ("PAYDAY  ·  Unichain Sepolia  ·  tx 0x0fb89e...aeddee  ·  block 69106258", WHITE),
    ("Status: SUCCESS  ·  Value: 0.01 ETH  ·  payday() -> PaydayReceived", GREEN),
])
captioned("lasna-address.png", "04-lasna-address.png", [
    ("REACTIVE CONTRACT  ·  Lasna  ·  0x9d5b6a0f...46cc792c", WHITE),
    ("REACTIVE EXECUTIONS [1]  ·  SUBSCRIPTIONS [1]  ·  CALLBACKS [1]", GREEN),
])
captioned("lasna-react-tx.png", "05-lasna-react-tx.png", [
    ("REACT  ·  Lasna  ·  tx 0xd47231d9...29eaf00  ·  block 9,538,801", WHITE),
    ("Status: SUCCESS  ·  trigger()  ·  log chainId 1301 (Unichain Sepolia)", GREEN),
])
captioned("unichain-callback-tx.png", "06-callback-tx.png", [
    ("CALLBACK  ·  Unichain Sepolia  ·  tx 0x02880daa...2cc9a  ·  block 69106260", WHITE),
    ("Status: SUCCESS  ·  Deliver Callback -> splitPayday()  ·  PaydaySplit", GREEN),
])

# ---------------------------------------------------------------- 7. RESULT (24s)
img, d = base()
title_block(d, "RESULT  ·  VERIFIED ON-CHAIN 29 NOV 2026", "0.01 ETH in  →  split 50 / 30 / 20", y=130)
rows = [
    ("SAVINGS", "0.005 ETH", "50%", PINK),
    ("BILLS",   "0.003 ETH", "30%", CYAN),
    ("FUN",     "0.002 ETH", "20%", GREEN),
]
y = 280
for name, amt, pct, col in rows:
    d.rectangle([80, y, 1200, y + 78], fill=CARD)
    d.rectangle([80, y, 92, y + 78], fill=col)
    d.text((120, y + 22), name, font=font(F_TITLE, 32), fill=WHITE)
    d.text((560, y + 22), amt, font=font(F_TITLE, 32), fill=WHITE)
    d.text((1020, y + 22), pct, font=font(F_TITLE, 32), fill=col)
    y += 98
d.text((80, 600), "pending = 0  ·  totalSplits = 1  ·  bills 0.003 / fun 0.002 ETH exact on-chain",
       font=font(F_MONO, 22), fill=YELLOW)
save(img, "07-result.png")

# ---------------------------------------------------------------- 8. CODE WALK-THROUGH (25s)
img, d = base()
title_block(d, "HOW IT WORKS  ·  30-SECOND CODE TOUR", "react()  →  callback  →  split", y=120, tsize=52)
steps = [
    ("1  react(log)  —  Lasna", "PaydayReceived event (topic0, chain 1301) -> splitsRequested += 1", CYAN),
    ("2  requestCallback  —  Reactive", "requestCallbackV_1_0() asks the network to call back Unichain", WHITE),
    ("3  splitPayday()  —  Unichain", "only the callback proxy (0x775c...466C1) can call it — auth enforced", PINK),
    ("4  split 50 / 30 / 20", "savings 0.005 / bills 0.003 / fun 0.002 ETH  ·  dust -> fun", GREEN),
]
y = 245
for head, body, col in steps:
    d.text((80, y), head, font=font(F_TITLE, 28), fill=col)
    y += 40
    for ln in wrap(d, body, font(F_BODY, 24), 1120):
        d.text((80, y), ln, font=font(F_BODY, 24), fill=WHITE)
        y += 34
    y += 24
d.text((80, 648), "forge test: 19 passed, 0 failed  (12 PaydaySplitter + 7 PaydayReactive)",
       font=font(F_MONO, 22), fill=YELLOW)
save(img, "08-code.png")

# ---------------------------------------------------------------- 9. END CARD (8s)
img, d = base()
d.text((80, 90), "PAYDAY SPLITTER  ·  REACTIVE OMNI BUILDATHON",
       font=font(F_MONO, 24), fill=CYAN)
d.text((80, 170), "Set it. Forget it.", font=font(F_TITLE, 72), fill=WHITE)
d.text((80, 270), "It splits itself.", font=font(F_TITLE, 72), fill=PINK)
d.text((80, 400), "Repo:  github.com/backburner036-prog/payday-splitter",
       font=font(F_MONO, 24), fill=WHITE)
d.text((80, 450), "PaydaySplitter (Unichain Sepolia 1301):",
       font=font(F_MONO, 22), fill=MUTED)
d.text((80, 480), "0xf20756b8a3d7ffeb14f86e9f5aeb2fa2fb10363e",
       font=font(F_MONO, 22), fill=WHITE)
d.text((80, 530), "PaydayReactive (Reactive Lasna 5318007):",
       font=font(F_MONO, 22), fill=MUTED)
d.text((80, 560), "0x9d5b6a0f23203eca39be9756a536b05946cc792c",
       font=font(F_MONO, 22), fill=WHITE)
d.text((80, 630), "Track: Set It and Forget It  ·  Demo recorded 29 Nov 2026",
       font=font(F_MONO, 20), fill=MUTED)
save(img, "09-end.png")

print("ALL SLIDES DONE")
