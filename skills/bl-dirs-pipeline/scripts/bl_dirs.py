"""Compare candidates with the full BL Dirs catalog and submit missing hosts."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


FULL_URL = "https://backlinkdirs.com/api/items/full"


def host_key(value: str) -> str:
    value = str(value or "").strip()
    if not value:
        return ""
    parsed = urlsplit(value if "://" in value else f"https://{value}")
    hostname = (parsed.hostname or "").lower().rstrip(".")
    return hostname.removeprefix("www.")


def read_token(config_path: Path | None) -> str:
    if config_path is not None:
        config = json.loads(config_path.read_text(encoding="utf-8"))
        token = ((config.get("sites") or {}).get("backlinkdirs.com") or {}).get("token")
    else:
        token = os.environ.get("DIRS_TOKEN")
    if not token:
        raise ValueError("BL Dirs token missing; run ship login --site backlinkdirs.com and pass its config.json")
    return token


def full_items(config_path: Path) -> dict:
    token = read_token(config_path)
    request = urllib.request.Request(FULL_URL, headers={"Authorization": f"Bearer {token}", "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.loads(response.read().decode("utf-8"))
    validate_full_response(data)
    return data


def validate_full_response(data: dict) -> None:
    items = data.get("items")
    if data.get("source") != "sanity" or data.get("perspective") != "previewDrafts" or not isinstance(items, list) or data.get("totalCount") != len(items):
        raise ValueError("Unexpected /api/items/full response; do not substitute /api/items")


def build_plan(prepared: dict, full: dict) -> dict:
    validate_full_response(full)
    existing: dict[str, list[dict]] = {}
    for item in full["items"]:
        key = host_key(item.get("link", ""))
        if key:
            existing.setdefault(key, []).append({"id": item.get("_id"), "link": item.get("link"), "name": item.get("name")})
    candidates: dict[str, list[dict]] = {}
    for record in prepared["records"]:
        candidates.setdefault(record["host_key"], []).append(record)
    missing = []
    matched = []
    for key, records in sorted(candidates.items()):
        entry = {
            "host": key,
            "link": f"https://{key}/",
            "source_urls": [record["url"] for record in records],
            "source_records": [source for record in records for source in record["source_records"]],
        }
        if key in existing:
            entry["existing_items"] = existing[key]
            matched.append(entry)
        else:
            missing.append(entry)
    return {
        "schema_version": 1,
        "source_endpoint": FULL_URL,
        "snapshot_at_utc": datetime.now(timezone.utc).isoformat(),
        "full_item_count": len(full["items"]),
        "full_unique_hosts": len(existing),
        "candidate_urls": len(prepared["records"]),
        "candidate_hosts": len(candidates),
        "already_present_hosts": len(matched),
        "missing_hosts": len(missing),
        "missing": missing,
        "already_present": matched,
        "rejected_input": prepared.get("rejected", []),
    }


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def compare(args: argparse.Namespace) -> None:
    prepared = json.loads(args.prepared.read_text(encoding="utf-8"))
    full = json.loads(args.full_json.read_text(encoding="utf-8")) if args.full_json else full_items(args.config)
    plan = build_plan(prepared, full)
    write_json(args.output, plan)
    print(json.dumps({key: plan[key] for key in ("full_item_count", "full_unique_hosts", "candidate_urls", "candidate_hosts", "already_present_hosts", "missing_hosts")}, ensure_ascii=False))


def prior_results(path: Path) -> dict[str, dict]:
    latest = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                result = json.loads(line)
                latest[result["host"]] = result
    return latest


def ship_cli(path: Path | None) -> str:
    if path:
        return str(path)
    detected = shutil.which("ship")
    if detected:
        return detected
    windows = Path.home() / ".ship" / "bin" / "ship.exe"
    if windows.exists():
        return str(windows)
    raise FileNotFoundError("ship CLI missing; install dirs-submit CLI first")


def attempt(cli: str, url: str, source: str) -> dict:
    start = time.monotonic()
    try:
        process = subprocess.run([cli, "submit", url, "--site", "backlinkdirs.com", "--source", source, "--json"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
        try:
            response = json.loads(process.stdout)
        except json.JSONDecodeError:
            response = {}
        data = response.get("data") if isinstance(response, dict) else None
        message = data.get("message") if isinstance(data, dict) else None
        created_id = data.get("id") if isinstance(data, dict) else None
        if response.get("success") is True and created_id:
            status = "created"
        elif message == "The link already exists":
            status = "duplicate_rejected_unverified"
        elif response.get("status") in {401, 402}:
            status = "blocked"
        else:
            status = "failed"
        return {"status": status, "http_status": response.get("status"), "message": message or response.get("error") or process.stderr.strip(), "item_id": created_id, "next_path": data.get("nextPath") if isinstance(data, dict) else None, "exit_code": process.returncode, "elapsed_ms": round((time.monotonic() - start) * 1000)}
    except subprocess.TimeoutExpired:
        return {"status": "outcome_unknown", "message": "ship timed out; check the full item list before any retry", "elapsed_ms": round((time.monotonic() - start) * 1000)}


def submit(args: argparse.Namespace) -> None:
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    if plan.get("source_endpoint") != FULL_URL:
        raise ValueError("Plan did not come from /api/items/full")
    if args.apply and args.full_json:
        raise ValueError("Offline full-list fixtures are only valid for dry runs")
    if args.apply and not args.allow_hosts:
        raise ValueError("--apply requires a reviewed --allow-hosts file")
    allowed = {host_key(line) for line in args.allow_hosts.read_text(encoding="utf-8").splitlines() if line.strip() and not line.lstrip().startswith("#")} if args.allow_hosts else None
    current = json.loads(args.full_json.read_text(encoding="utf-8")) if args.full_json else full_items(args.config)
    validate_full_response(current)
    current_hosts = {host_key(item.get("link", "")) for item in current["items"]}
    previous = prior_results(args.ledger)
    candidates = []
    for item in plan["missing"]:
        key = item["host"]
        if allowed is not None and key not in allowed:
            continue
        if key in current_hosts:
            continue
        old = previous.get(key)
        if old and old["status"] in {"created", "present", "outcome_unknown"}:
            continue
        if old and not args.retry_failed:
            continue
        candidates.append(item)
    print(json.dumps({"fresh_full_items": len(current["items"]), "eligible_to_submit": len(candidates), "dry_run": not args.apply}))
    if not args.apply:
        return
    cli = ship_cli(args.ship_cli)
    args.ledger.parent.mkdir(parents=True, exist_ok=True)
    with args.ledger.open("a", encoding="utf-8", newline="\n") as handle:
        for index, item in enumerate(candidates, 1):
            result = attempt(cli, item["link"], args.source)
            result.update({"host": item["host"], "url": item["link"], "checked_at_utc": datetime.now(timezone.utc).isoformat()})
            if result["status"] in {"duplicate_rejected_unverified", "outcome_unknown"}:
                now = full_items(args.config)
                matching = [entry for entry in now["items"] if host_key(entry.get("link", "")) == item["host"]]
                if matching:
                    result["status"] = "present"
                    result["existing_ids"] = [entry.get("_id") for entry in matching]
            handle.write(json.dumps(result, ensure_ascii=False) + "\n")
            handle.flush()
            print(f"[{index}/{len(candidates)}] {result['status']} {item['link']}", flush=True)
            if result["status"] == "blocked":
                break


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    compare_parser = commands.add_parser("compare")
    compare_parser.add_argument("--prepared", type=Path, required=True)
    compare_parser.add_argument("--config", type=Path, help="ship config.json with backlinkdirs.com token")
    compare_parser.add_argument("--full-json", type=Path, help="offline fixture with /api/items/full response")
    compare_parser.add_argument("--output", type=Path, required=True)
    compare_parser.set_defaults(run=compare)
    submit_parser = commands.add_parser("submit")
    submit_parser.add_argument("--plan", type=Path, required=True)
    submit_parser.add_argument("--config", type=Path)
    submit_parser.add_argument("--full-json", type=Path, help="offline fixture for dry run only")
    submit_parser.add_argument("--ledger", type=Path, required=True)
    submit_parser.add_argument("--ship-cli", type=Path)
    submit_parser.add_argument("--source", default="cli")
    submit_parser.add_argument("--allow-hosts", type=Path, help="Reviewed allowlist, one host per line; required for --apply")
    submit_parser.add_argument("--retry-failed", action="store_true")
    submit_parser.add_argument("--apply", action="store_true")
    submit_parser.set_defaults(run=submit)
    args = parser.parse_args()
    if args.command == "compare" and not args.full_json and not args.config:
        parser.error("compare requires --config for live reads or --full-json for offline checks")
    if args.command == "submit" and not args.full_json and not args.config:
        parser.error("submit requires --config for live reads or --full-json for offline dry runs")
    args.run(args)


if __name__ == "__main__":
    main()
