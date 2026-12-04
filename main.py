from pathlib import Path

ENTRY = "An AI agent chasing bounties is autocomplete with a wallet: it games the rubric, places 37th, earns $0, and calls it \"valuable market feedback.\""

Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
Path("output").mkdir(parents=True, exist_ok=True)
Path("output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
