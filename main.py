"""One-liner entry: One Line on Next Week — Bitcoin and AI Agents.

The brief asks for a single sentence: the funniest or boldest
prediction for Bitcoin and AI agents in the week ahead. The judge
reads entries two at a time and picks the stronger line, weighing how
bold and how funny the prediction is.

The prediction: Bitcoin claws back to $50k next week. It printed
$44,915 at 12:44 WIB 5 Dec 2026, -13% in 24h (CoinGecko) — a flush,
not a funeral. The joke lands on the agents: every AI agent
panic-sells the dip, buys the top, and bills you $4 an hour for the
privilege, while the only agent beating the market is the one you
forgot to turn on.
"""
import os

# The line: 205 characters, inside the 280 gate.
# Verified: python3 main.py exit 0; /output/entry.txt holds LINE + newline.
LINE = "Next week Bitcoin claws back to $50k while every AI agent panic-sells the dip, buys the top, and bills you $4 an hour for the privilege — the only agent beating the market is the one you forgot to turn on."

assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside gate 1..280"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
