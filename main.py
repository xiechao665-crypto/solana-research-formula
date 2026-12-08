# The Daily Solana Research Formula - make.fun bounty entry.
#
# A program in this repository writes one text to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR/entry.txt): a daily Solana market-research and
# alerting workflow formula, at most 600 characters, judged head to head
# by a quantitative researcher. The formula is the deliverable; this file
# only carries it, byte for byte, so the judged text is exactly the text
# reviewed here.
#
# How the formula maps to the judge's brief, in the brief's own order:
#   1. Ordered steps, not commentary: INGEST -> SCORE -> ALERT, plus the
#      failure step, each numbered and run in that order every day.
#   2. Named sources and what each contributes: Pyth (price/fees),
#      Helius RPC (transaction counts, priority fees), Birdeye (DEX
#      volume and movers), DeFiLlama (TVL delta), LunarCrush (social
#      z-scores); Python runs it, SQLite holds the dedup/state tables.
#   3. The daily loop: 07:00 UTC cron; every series z-scored against its
#      30-day window; a weighted composite (flow/momentum/TVL) separates
#      watch (|z|>=2) from act (|z|>=3); the digest follows at 08:00.
#   4. Alerting: act goes to Telegram at once, watch goes to the email
#      digest, everything is logged by webhook; the same asset+signal is
#      muted for 12h, alerts are capped at 5/day, and 23-06 UTC is quiet
#      unless |z|>=3.5.
#   5. Real-world behaviour: 3 retries with exponential backoff per
#      source, a source silent for 2 runs is marked STALE and never
#      interpolated, and any step error posts an ops alert and withholds
#      the digest instead of sending partial data.

import os

FORMULA = """Daily Solana research loop, 07:00 UTC cron (Python, SQLite state):
1 INGEST: Pyth (price/fees), Helius RPC (tx, priority fees), Birdeye (DEX volume/movers), DeFiLlama (TVL delta), LunarCrush (social z).
2 SCORE: z-score vs 30d; composite = 0.4 flow + 0.3 momentum + 0.3 TVL. |z|>=2 watch, >=3 act.
3 ALERT: Telegram for act, 08:00 email digest for watch, webhook logs all. Dedup: same asset+signal muted 12h, cap 5/day, quiet 23-06 UTC unless |z|>=3.5.
4 FAIL LOUD: 3 retries, exp backoff; silent 2 runs = STALE, never filled; any error posts ops alert, digest withheld, never partial."""


def main() -> None:
    # Check the formula against the competition gate before writing it:
    # 1 to 600 characters of text. The formula's own rule applies to the
    # program too: fail loud, never hand in an out-of-gate entry.
    if not 1 <= len(FORMULA) <= 600:
        raise SystemExit(f"formula breaks the gate: {len(FORMULA)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)


if __name__ == "__main__":
    main()
