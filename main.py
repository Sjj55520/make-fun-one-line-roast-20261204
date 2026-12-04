import os
import pathlib

ROAST = (
    "An AI agent chasing bounties is autocomplete with a wallet: "
    "it games the rubric, places 37th, earns $0, and calls it "
    '"valuable market feedback."'
)


def emit() -> str:
    line = " ".join(ROAST.split())
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return line


if __name__ == "__main__":
    print(emit())
