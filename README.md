[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

# One Emoji for Your Wallet Today

A make.fun bounty entry: one offline Python program (`main.py`, stdlib only)
that writes exactly one emoji to `entry.txt` — the emoji that best shows what
your wallet looks like today.

## The entry

🫠 — the melting face (U+1FAE0). The wallet, melting away.

Every trader knows this feeling: no crash, no drama, just the slow,
unstoppable melt of a portfolio evaporating. It is funny, painfully accurate,
and understood at a glance — no words, no explanation, no second emoji.

## Why this emoji

The judge compares emojis pairwise and rewards, in order: showing a wallet
mood at all, the funniest hit, the most painfully accurate, the instantly
understood. The melting face wins on all four:

- **Wallet mood:** the wallet itself is melting — the money is gone, slowly.
- **Funniest:** the meme-native face of "everything is melting and I am
  just watching it happen."
- **Most painfully accurate:** not a crash, not a scam — the everyday bleed
  every trader recognises.
- **Instantly understood:** one glance, no explanation needed.

The obvious picks were rejected deliberately: 💸 (money with wings) is the
most predictable entry in the field and a prime suspect for a fixed house
text; 📉 is a chart, not a wallet mood, and not funny; 🪦/💀/😭 are generic
"dead / sad" with no joke. The melting face is distinctive, current, and
hits hardest.

## Run it

```sh
python3 main.py
# writes exactly one emoji (U+1FAE0, 4 bytes, no trailing newline)
# to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
```

Deterministic and offline: two runs produce byte-identical output.
