import os

LINE = (
    "I'd put 65% on it: by end-2027, AI agents settle 90%+ of their "
    "payments in stablecoins, not BTC; Bitcoin is their savings account, "
    "with under 10,000 BTC in agent-controlled wallets."
)

assert 1 <= len(LINE) <= 200, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
