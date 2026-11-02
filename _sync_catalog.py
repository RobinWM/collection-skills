import json
import pathlib

root = pathlib.Path(r"c:\Users\wangmeng\.agents")
dirs = sorted(p.name for p in (root / "skills").iterdir() if p.is_dir())
lock = json.loads((root / ".skill-lock.json").read_text(encoding="utf-8"))
keys = sorted(lock["skills"])
kept = {name: lock["skills"][name] for name in dirs}
missing = [name for name in dirs if name not in lock["skills"]]
if missing:
    raise SystemExit(f"missing lock entries: {missing}")
lock["skills"] = kept
text = json.dumps(lock, ensure_ascii=False, indent=2) + "\n"
(root / ".skill-lock.json").write_text(text, encoding="utf-8", newline="\n")
print(f"kept {len(kept)} skills")
