# SPDX-License-Identifier: MIT
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (1-200 characters, one line).
Standard library only.
"""

import os

PREDICTION = (
    "In 2027, AI agents paying each other will become crypto's biggest use "
    "case, and machine-to-machine transfers will outnumber human payments "
    "on-chain for the first time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
