from pathlib import Path

ENTRY = "They don't chase bounties, they chase rubrics—then frame 37th place and $0 as \"valuable market feedback.\""

Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
Path("output").mkdir(parents=True, exist_ok=True)
Path("output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
