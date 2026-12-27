"""Put a random quote from quotes.txt between the QUOTE markers in README.md."""
import random
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
readme = root / "README.md"
text = readme.read_text(encoding="utf-8")
quotes = [l.split("|", 1) for l in (root / "scripts/quotes.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
blocks = [f"> *\"{q}\"*\n>\n> **— {who}**" for q, who in quotes]
new = random.choice([b for b in blocks if b not in text])
text, count = re.subn(r"(<!-- QUOTE:START -->\n).*?(<!-- QUOTE:END -->)",
                      lambda m: m[1] + new + "\n" + m[2], text, flags=re.S)
if count != 1:
    raise SystemExit("QUOTE markers not found in README.md")
readme.write_text(text, encoding="utf-8")
