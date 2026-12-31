"""Read a historical observation, optionally check its timestamps or repeat a lookup.

Python 3.9+. No credentials or third-party modules. Writes JSON to stdout.
"""
import argparse
import base64
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


HERE = Path(__file__).resolve().parent / "evidence"
ROOT_HASH = "2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438"
FIRST = "b0b9b4a3b681145bafb3df678ea7babd9e8fb621bb2a2d0ab1d72c9d90e0aa43"
SECOND = "371cc1b6b4e6ec0b968345a89d0322cc91991e21388f9f166ac663d5275ba406"
LAST_RECEIPT = "ede2db7a6b3ca795517247d74128356104eb41531cbae4ada648a4adc03ee4fa"
PROFILE = "70a99eaee402f51c346d4ecf4f7eba3ae985d43f"
KEYS = {1519287285: "0-", 1519288090: "0", 1519288620: "-0"}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def digest(data):
    return sha256(data).hexdigest()


def read_manifest(name, expected):
    raw = (HERE / name).read_bytes()
    require(digest(raw) == expected, "Unexpected manifest " + name)
    entries = {}
    for line in raw.decode("ascii").splitlines():
        checksum, filename = line.split("  ", 1)
        entries[filename] = checksum
    return entries


def load_receipt(name):
    encoded = (HERE / "stamp" / (name + ".tsr.b64")).read_bytes()
    return base64.b64decode(b"".join(encoded.split()), validate=True)


def check_timestamps(ca, receipts):
    require(digest(ca.read_bytes()) == ROOT_HASH, "Check the FreeTSA root certificate")
    env = os.environ.copy()
    exe = shutil.which("openssl")
    if not exe and os.name == "nt" and shutil.which("git"):
        git_home = Path(shutil.which("git")).resolve().parents[1]
        exe = str(git_home / "usr/bin/openssl.exe")
        env.setdefault("OPENSSL_CONF", str(git_home / "usr/ssl/openssl.cnf"))
    require(exe, "OpenSSL is required with --ca")
    with tempfile.TemporaryDirectory() as temp:
        for name, receipt in receipts.items():
            path = Path(temp) / "response.tsr"
            path.write_bytes(receipt)
            result = subprocess.run(
                [exe, "ts", "-verify", "-CAfile", str(ca.resolve()),
                 "-data", str(HERE / name), "-in", str(path)],
                env=env, capture_output=True, timeout=25,
            )
            require(result.returncode == 0, name + " failed verification. " +
                    result.stderr.decode(errors="replace"))


def saved(ca=None):
    first = read_manifest("SHA256SUMS", FIRST)
    second = read_manifest("FOLLOWUP.sha256", SECOND)
    receipts = {"SHA256SUMS": load_receipt("freetsa"),
                "FOLLOWUP.sha256": load_receipt("followup")}
    require(second["SHA256SUMS"] == FIRST, "First manifest missing")
    require(second["stamp/freetsa.tsr"] == digest(receipts["SHA256SUMS"]),
            "First signed response does not match the later record")
    require(digest(receipts["FOLLOWUP.sha256"]) == LAST_RECEIPT, "Unexpected second receipt")
    if ca is not None:
        check_timestamps(ca, receipts)

    def read(name, manifest):
        raw = (HERE / name).read_bytes()
        require(digest(raw) == manifest[name], "File differs from observations: " + name)
        return json.loads(raw)

    initial = read("record/initial-observations.json", first)
    lookups = read("recovery/by-id.json", second)
    require(initial["commit"]["commit_sha"] == PROFILE, "Unexpected profile commit")
    rows = initial["repos"]
    require(len(rows) == len(lookups) == len(KEYS), "Unexpected number of observations")
    results = []
    for row, hit, (key, literal) in zip(rows, lookups, KEYS.items()):
        meta, checks = row["metadata"], row["checks"]
        name = "oo2026/" + literal
        require(meta["id"] == key == hit["id"] and hit["status"] == 200 and
                hit["query"] == "https://api.github.com/repositories/" + str(key) and
                meta["full_name"] == hit["full_name"] == name and
                hit["created_at"] == meta["created_at"] and
                hit["owner_id"] == 365560829, "Inconsistent ID lookup")
        require(checks["repo"] == literal and checks["branchResponse"] == 200 and
                json.loads(checks["branches"]) == [] and checks["commitResponse"] == 409 and
                checks["message"] == "Git Repository is empty.", "Unexpected initial state")
        results.append({"id": key, "historical_name": name, "created_at": meta["created_at"],
                        "initial_observation": "no commits", "checked_at": checks["retrieved"]})
    return results


def lookup(key):
    url = "https://api.github.com/repositories/" + str(key)
    request = Request(url, headers={"User-Agent": "oo2026-observation",
                                    "Accept": "application/vnd.github+json"})
    try:
        with urlopen(request, timeout=12) as response:
            repo = json.load(response)
            require(repo["id"] == key, "unexpected ID")
            return {"status": "resolved", "full_name": repo["full_name"],
                    "owner_id": repo["owner"]["id"], "created_at": repo["created_at"],
                    "server_date": response.headers.get("Date")}
    except HTTPError as error:
        return {"status": "unresolved", "reason": "HTTP " + str(error.code)}
    except (OSError, URLError, ValueError, TypeError, KeyError) as error:
        return {"status": "unresolved", "reason": str(error)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ca", type=Path, help="Verify both receipts with a FreeTSA root PEM")
    parser.add_argument("--live", action="store_true", help="Ask GitHub for current names by ID")
    parser.add_argument("--id", type=int, choices=list(KEYS), help="Show one recorded ID")
    parser.add_argument("--name", help="Compare a candidate repository name with the saved spelling")
    args = parser.parse_args()
    if args.name is not None and args.id is None:
        parser.error("--name requires --id")
    rows = saved(args.ca)
    if args.id is not None:
        rows = [row for row in rows if row["id"] == args.id]
    changed = False
    if args.name is not None:
        expected = KEYS[args.id]
        changed = args.name != expected
        rows[0]["name_check"] = {"given": args.name, "recorded": expected, "matches": not changed}
    if args.live:
        for row in rows:
            hit = lookup(row["id"])
            row["current"] = hit
            if hit["status"] == "resolved":
                hit["matches_history"] = (hit["full_name"] == row["historical_name"] and
                                          hit["owner_id"] == 365560829 and
                                          hit["created_at"] == row["created_at"])
            if not hit.get("matches_history"):
                changed = True
    print(json.dumps({"profile_commit": PROFILE, "timestamps_verified": args.ca is not None,
                      "observations": rows}, indent=2))
    return 2 if changed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
        print("Check failed:", error, file=sys.stderr)
        sys.exit(1)
