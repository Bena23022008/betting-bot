"""Náhled pro kontrolu (testovací běh): PNG prvních zápasů do složky preview/."""
import json
import os
import sys

from .discord import match_messages

if __name__ == "__main__":
    payload = json.load(open(sys.argv[1], encoding="utf-8"))
    os.makedirs("preview", exist_ok=True)
    ms = sorted(payload["matches"], key=lambda m: -len(m.get("reasons") or []))[: int(sys.argv[2]) if len(sys.argv) > 2 else 3]
    for i, m in enumerate(ms):
        for j, (_, pngs) in enumerate(match_messages(m)):
            for k, png in enumerate(pngs or []):
                open(f"preview/m{i}_{j}_{k}.png", "wb").write(png)
    print("Náhled:", sorted(os.listdir("preview")))
