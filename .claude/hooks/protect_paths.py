#!/usr/bin/env python3
# Block edits to sensitive/generated/state files unless explicitly requested.


import json, os, sys


BLOCK_SUBSTR = [
    "/.env", "/secrets/", "/.git/",
    "package-lock.json", "poetry.lock", "Cargo.lock", "Gemfile.lock",
    "composer.lock", "pnpm-lock.yaml", "yarn.lock",
    ".terraform", ".tfstate", ".tfstate.backup"
]




def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(1)
    if data.get("tool_name") not in ("Edit", "Write"):
        sys.exit(1)
    path = (data.get("tool_input") or {}).get("file_path", "")
    if not path:
        sys.exit(1)
    normalized = os.path.normpath(path)
    if any(s in normalized for s in BLOCK_SUBSTR):
        print(
            f"Protected path: {normalized}. Ask explicitly before editing.",
            file=sys.stderr,
        )
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
