# The Funniest One-Line Thing Your Laptop Said Before Dying
# A laptop's last words: resigned, sarcastic, and taking revenge on the
# one document its owner actually cared about.
from pathlib import Path

LINE = "Goodbye. I saved nothing, I regret nothing, and your thesis was mid."

# Gate: the competition allows 1 to 120 characters, no more.
assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars"

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
