#!/usr/bin/env python3
"""
If yamllint is installed and YAML files are staged, lint them before committing.
Blocks on lint failures; warns (but does not block) if yamllint is missing.
"""


import json, os, shlex, subprocess, sys




def staged_yaml_paths() -> list[str]:
    try:
        out = subprocess.check_output(
            ["bash", "-lc", "git diff --cached --name-only --diff-filter=ACM"]
        ).decode()
    except Exception:
        return []
    files = [l.strip() for l in out.splitlines() if l.strip()]
    return [f for f in files if f.endswith((".yml", ".yaml"))]




def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(1)
    if data.get("tool_name") != "Bash":
        sys.exit(1)
    cmd = (data.get("tool_input") or {}).get("command", "")
    if "git commit" not in cmd:
        sys.exit(0)

    yaml_files = staged_yaml_paths()
    if not yaml_files:
        sys.exit(0)

    # Check yamllint availability
    have = subprocess.call(["bash", "-lc", "command -v yamllint >/dev/null 2>&1"]) == 0
    if not have:
        print(
            "yamllint not found. Add it to the project and record it in 90-project-notes.md",
            file=sys.stderr,
        )
        # Do not block if not installed
        sys.exit(0)

    # Run yamllint on staged YAML files
    cmdline = ["bash", "-lc", "yamllint -s " + " ".join(shlex.quote(p) for p in yaml_files)]
    rc = subprocess.call(cmdline)
    if rc != 0:
        print("yamllint failed for staged YAML files.", file=sys.stderr)
        sys.exit(2)

    sys.exit(0)


if __name__ == "__main__":
    main()
