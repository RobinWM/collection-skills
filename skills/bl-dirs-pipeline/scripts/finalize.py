"""Set links created by this run to HTTPS host roots and featured=false."""

from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

from bl_dirs import host_key


API_VERSION = "2024-08-01"


def read_env(path: Path) -> dict[str, str]:
    values = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip('"').strip("'")
    for key in ("NEXT_PUBLIC_SANITY_PROJECT_ID", "NEXT_PUBLIC_SANITY_DATASET", "SANITY_API_TOKEN"):
        if not values.get(key):
            raise ValueError(f"Missing {key} in {path}")
    return values


def request_json(url: str, token: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    request = urllib.request.Request(url, data=data, method="POST" if body is not None else "GET", headers={"Authorization": f"Bearer {token}", "Accept": "application/json", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def read_items(env: dict[str, str], ids: list[str]) -> list[dict]:
    project, dataset = env["NEXT_PUBLIC_SANITY_PROJECT_ID"], env["NEXT_PUBLIC_SANITY_DATASET"]
    results = []
    for start in range(0, len(ids), 100):
        literal = ",".join(json.dumps(item_id) for item_id in ids[start:start + 100])
        query = f'*[_type == "item" && _id in [{literal}]]{{_id,link,featured,submitLink}}'
        url = f"https://{project}.api.sanity.io/v{API_VERSION}/data/query/{dataset}?{urllib.parse.urlencode({'query': query})}"
        results.extend(request_json(url, env["SANITY_API_TOKEN"])["result"])
    return results


def created_ids(ledgers: list[Path]) -> dict[str, str]:
    result = {}
    for path in ledgers:
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            entry = json.loads(line)
            if entry.get("status") == "created" and entry.get("item_id"):
                result[entry["item_id"]] = entry["host"]
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, action="append", required=True)
    parser.add_argument("--env-file", type=Path, required=True, help="BL Dirs project environment file; never copy it into reports")
    parser.add_argument("--apply", action="store_true", help="Apply patches; otherwise report a dry run")
    args = parser.parse_args()
    env = read_env(args.env_file)
    ids = created_ids(args.ledger)
    if not ids:
        print(json.dumps({"created_items": 0, "patches": 0}))
        return
    current = read_items(env, list(ids))
    if len(current) != len(ids):
        raise ValueError(f"Expected {len(ids)} created items; found {len(current)}")

    changes = []
    for item in current:
        key = ids[item["_id"]]
        if host_key(item.get("link", "")) != key:
            raise ValueError(f"Host changed for item {item['_id']}; inspect it before updating")
        target = f"https://{key}/"
        if item.get("link") != target or item.get("featured") is not False:
            changes.append({"id": item["_id"], "old_link": item.get("link"), "new_link": target, "old_featured": item.get("featured"), "submitLink": item.get("submitLink")})
    print(json.dumps({"created_items": len(ids), "patches": len(changes), "link_changes": sum(change["old_link"] != change["new_link"] for change in changes), "dry_run": not args.apply}))
    if not args.apply or not changes:
        return

    project, dataset = env["NEXT_PUBLIC_SANITY_PROJECT_ID"], env["NEXT_PUBLIC_SANITY_DATASET"]
    mutate_url = f"https://{project}.api.sanity.io/v{API_VERSION}/data/mutate/{dataset}"
    for start in range(0, len(changes), 100):
        batch = changes[start:start + 100]
        mutations = [{"patch": {"id": change["id"], "set": {"link": change["new_link"], "featured": False}}} for change in batch]
        request_json(mutate_url, env["SANITY_API_TOKEN"], {"mutations": mutations})

    after = {item["_id"]: item for item in read_items(env, list(ids))}
    invalid = [change["id"] for change in changes if after[change["id"]].get("link") != change["new_link"] or after[change["id"]].get("featured") is not False or after[change["id"]].get("submitLink") != change["submitLink"]]
    print(json.dumps({"verified": len(ids) - len(invalid), "invalid_ids": invalid}, ensure_ascii=False))
    if invalid:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
