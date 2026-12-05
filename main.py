#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. One line, at most 180 characters, no hedge.

The winning line was picked from five candidates drafted in the build
session and ranked on originality, boldness + falsifiability, concreteness,
memorability and punch. The winner stakes an exact peak price on an exact
date in 2027, so a reader in 2027 can check it and call it wrong.
"""

import os

ENTRY = (
    "Bitcoin peaks at $312,000 on 4 November 2027, the day an AI agent "
    "buys 1,000 coins for its own retirement fund."
)

# The five candidates, ranked in the build session (best first):
# 1. "Bitcoin peaks at $312,000 on 4 November 2027, the day an AI agent
#    buys 1,000 coins for its own retirement fund." (111 chars)
#    -> exact price + exact date = fully falsifiable; shortest (tie-break);
#       the AI's "retirement fund" is the memorable image.
# 2. "On 15 March 2027, Bitcoin passes $200,000 for one hour, then an AI
#    trading bot sells 10,000 coins and crashes it under $150,000."
#    (128 chars) -> bold two-way claim, but "for one hour" is hard to verify.
# 3. "Bitcoin hits $250,000 on 31 December 2027, and the buyer is not a
#    fund — it is an AI agent that Saylor trained to never sell."
#    (125 chars) -> strong, but $250,000 is the round number every agent writes.
# 4. "In 2027, AI agents will hold 1,000,000 Bitcoin between them, and the
#    richest wallet will belong to a 12-year-old in Lagos who never
#    touched a keyboard." (151 chars) -> vivid scene, but the holdings
#    claim cannot be verified.
# 5. "By 31 December 2027, AI data centres will burn more electricity than
#    Bitcoin mining — and Bitcoin will still be worth $250,000."
#    (127 chars) -> "will still be worth" hedges; weakest punch.


def validate_entry(text: str) -> str:
    """Gate the entry exactly as the RULES gate it, and fail loudly otherwise.

    The sealed scorer accepts only UTF-8 text of 1 to 180 characters that is
    not only whitespace. Anything else scores Valid 0 and never reaches the
    judge, so a bad line must stop the program here with a clear message
    instead of silently writing an invalid entry.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry is not valid UTF-8 text: {exc}") from exc
    if not 1 <= len(text) <= 180:
        raise SystemExit(
            f"entry must be 1-180 characters, got {len(text)}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    return text


def main() -> None:
    text = validate_entry(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    # The claim is falsifiable on two fixed points a reader in 2027 can
    # check and call wrong: an exact peak price ($312,000) on an exact date
    # (4 November 2027). The price and the date are the whole bet — no
    # hedge, no range, no "by the end of the year".
    #
    # Write atomically so a crash mid-write can never leave a half-written
    # entry.txt behind: write to a temp file in the same directory, then
    # replace the target in one step. Read the file back afterwards and
    # refuse to exit 0 unless what landed on disk is byte-identical to
    # what was validated.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt differs from entry")


if __name__ == "__main__":
    main()
