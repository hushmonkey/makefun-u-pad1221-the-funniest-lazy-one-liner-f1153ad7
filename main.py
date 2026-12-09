from pathlib import Path

LINE = "I don't put things off; I delegate them to a future self who keeps forwarding them back with interest."
# BOS: derived from prefix delegate joke; ending softened from violent image to forwarding-with-interest twist.

out = Path("/output/entry.txt")
try:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
except OSError:
    Path("entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
