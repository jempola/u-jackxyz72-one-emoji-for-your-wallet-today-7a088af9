#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): the melting face, U+1FAE0.

Why this emoji (v1 pick)
------------------------
The brief: one emoji showing what your wallet looks like today; the
pairwise judge rewards, in order, (1) showing a wallet mood at all,
(2) the funniest hit, (3) the most painfully accurate, (4) instantly
understood by every trader.

Candidates weighed:
- U+1F4B8 MONEY WITH WINGS: the obvious pick — money flying away.
  Rejected as v1: it is the single most predictable entry, so the
  field will be full of byte-identical copies (identical files share
  one rate and only the earliest receipt places above its copies),
  and it is a prime suspect for one of the 3 fixed house texts
  (a byte-identical entry plays as that text and never enters the
  playoff).
- U+1F4C9 CHART DECREASING: instantly understood by traders, but it
  is a chart, not a wallet mood, and it is not funny — it loses on
  criterion 2 to anything with a comic hit.
- U+1FAE6 / U+1F480 / U+1F62D (tombstone, skull, loudly crying):
  generic "dead / broke" signals, no joke beyond "I am sad", and
  all likely crowded.
- U+1FAAB LOW BATTERY: clever ("wallet drained") but reads first as
  a phone battery, so it risks criterion 1 — it does not show a
  wallet.
- U+1F921 CLOWN FACE: funny ("I bought the top") but it shows the
  trader, not the wallet — same criterion-1 risk.
- U+1FAE0 MELTING FACE: the wallet itself is melting away. It is
  the current meme-native way to say "my portfolio is evaporating":
  funny, painfully accurate, and understood at a glance with no
  explanation. It names no coin, no chart, no tears — just the
  slow, unstoppable melt every trader recognises.

Revision pass (v2 — fresh candidates reconsidered before finalising)
---------------------------------------------------------------------
Second-round candidates, each judged head-to-head against U+1FAE0:
- U+1F573 U+FE0F HOLE: "money pit" needs the reader to supply the
  pit; on its own it is just a hole. Loses on criterion 4.
- U+1F940 WILTED FLOWER: poetic "portfolio wilted", but obscure —
  the judge has to work for it. Loses on criteria 2 and 4.
- U+1FAE5 DOTTED-LINE FACE: "my money is invisible" is clever, but
  it reads as a shy/invisible person, not a wallet. Criterion-1 risk.
- U+1F9FB TOILET PAPER: "paper hands" / "money is toilet paper" is
  funny inside crypto culture, but it is insider slang — the brief
  says obscurity for its own sake does not count. Loses on 4.
- U+1F480 SKULL / U+1FAE6 TOMBSTONE, revisited: one-note "RIP"
  joke, and the most crowded corner of the field. Melting beats
  tombstone on funniness (meme, self-aware) and on accuracy (the
  slow bleed is what most wallets actually do; total death is rare).
- U+1F4B8 MONEY WITH WINGS, revisited: the classic sight gag, seen
  a thousand times; the melting face is fresher and carries the
  holder's feeling, not just money leaving. Plus the duplicate /
  fixed-house-text risk stands. Melting wins.
- U+1F922 NAUSEATED FACE / U+1FAE8 SHAKING FACE: both show the
  trader's reaction, not the wallet — criterion-1 risk, same as
  the clown face.

Verdict of the revision pass: keep U+1FAE0. No other candidate
beats it on any of the four criteria, and several lose on the
first. The pick is confirmed, not merely carried over.

The output is exactly one Unicode code point, no trailing newline,
no extra whitespace, so the file is 1 character and 4 bytes.
"""

import os

# U+1FAE0 MELTING FACE — the wallet, melting.
EMOJI = "\U0001fae0"


def main() -> None:
    # The entry must be exactly one emoji: a single code point.
    assert len(EMOJI) == 1 and not EMOJI.isspace(), "entry must be one emoji"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
