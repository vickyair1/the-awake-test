import os
from pathlib import Path

setup = "It's midnight, the build is red, and the only test still passing "
punchline = "is the one that checks whether I'm awake."

line = setup + punchline
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
target = out_dir / "entry.txt"

out_dir.mkdir(parents=True, exist_ok=True)
target.write_text(line, encoding="utf-8")
