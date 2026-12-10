"""Convert the private career plan Markdown into a Worker secret JSON file."""

from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "output" / "취업준비_실행일정_20261102.md"
TARGET = ROOT / "tmp" / "admin_plan.json"


def clean(text):
    # The admin page displays external links. Local Markdown references are not deployed.
    return re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\)", r"\1", text.strip())


lines = SOURCE.read_text(encoding="utf-8").splitlines()
blocks = []
title = clean(lines[0].removeprefix("# "))
i = 1
while i < len(lines):
    line = lines[i].strip()
    if not line:
        i += 1
        continue
    if line.startswith("## ") or line.startswith("### "):
        level = 3 if line.startswith("### ") else 2
        blocks.append({"type": "heading", "level": level, "text": clean(line[level + 1:])})
        i += 1
    elif line.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            row = [clean(cell) for cell in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r"-+", cell) for cell in row):
                rows.append(row)
            i += 1
        if rows:
            blocks.append({"type": "table", "headers": rows[0], "rows": rows[1:]})
    elif re.match(r"^(?:\d+\. |\- )", line):
        ordered = bool(re.match(r"^\d+\. ", line))
        items = []
        while i < len(lines):
            current = lines[i].strip()
            pattern = r"^\d+\. " if ordered else r"^\- "
            if not re.match(pattern, current):
                break
            items.append(clean(re.sub(pattern, "", current, count=1)))
            i += 1
        blocks.append({"type": "list", "ordered": ordered, "items": items})
    else:
        parts = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(?:#|\||\d+\. |\- )", lines[i].strip()):
            parts.append(lines[i].strip())
            i += 1
        blocks.append({"type": "paragraph", "text": clean(" ".join(parts))})

TARGET.parent.mkdir(parents=True, exist_ok=True)
TARGET.write_text(json.dumps({"title": title, "blocks": blocks}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"Wrote {len(blocks)} blocks to {TARGET}")
