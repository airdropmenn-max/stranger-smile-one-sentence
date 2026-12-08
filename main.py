"""One sentence that makes a stranger smile.

Entry for make.fun bounty
u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

Writes a single warm, witty sentence to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only: no third-party imports, no network, no file reads.
"""

import os

SENTENCE = (
    "Your laugh from the next table just rescued a morning I never "
    "told anyone was bad, so consider this your official thank-you note."
)


def main() -> None:
    # Guard the gate before writing: one sentence, 1-280 characters.
    if not 1 <= len(SENTENCE) <= 280:
        raise ValueError("sentence must be 1-280 characters")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("sentence must end with exactly one period")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
