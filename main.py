"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: 1 to 280 characters, UTF-8 text.
Formula: H hook lock, C caption system, R retention map, T tool chain.
Applied beat by beat to "I Let My AI Farm a Testnet While I Slept" (30s).
Verified output: 275 chars, 1 line, UTF-8 — inside the 280-char gate.
"""

import os

MAX_CHARS = 280  # competition gate: entry must be 1-280 characters

HOOK = (
    "H 0-2s: alarm 06:00, wallet+$214; VO 'My AI farmed a testnet "
    "while I slept \u2014 02:00, WHAT?'"
)
CAPS = "C word-by-word white bold, yellow $/nums=proof, low."
RETENTION = (
    "R 8s 02:00, 15s 03:30, 22s 05:00, 26s loss, 29s balance "
    "+ Q opens tomorrow."
)
TOOLS = "T Runway 9:16, ElevenLabs .7, CapCut caps, cut on beat."

FORMULA = " ".join([HOOK, CAPS, RETENTION, TOOLS])


def main():
    assert 1 <= len(FORMULA) <= MAX_CHARS, (
        f"formula is {len(FORMULA)} chars, gate is 1-{MAX_CHARS}"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
