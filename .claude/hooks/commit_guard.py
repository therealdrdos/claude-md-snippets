#!/usr/bin/env python3
"""
Validate Conventional Commit headers:
- allowed types: feat, fix, docs, style, refactor, perf, test, chore, ci, build, revert
- header max length: 80
- subject case: lower-case or sentence-case
Blocks (exit 2) on non-conformant messages.
"""


import json, re, sys, shlex, os


ALLOWED = (
    "feat|fix|docs|style|refactor|perf|test|chore|ci|build|revert"
)
HEADER_RE = re.compile(rf"^(?:{ALLOWED})(?:\([a-z0-9_\-.]+\))?!?: .+$")


def is_sentence_case(s: str) -> bool:
    # Simple sentence-case heuristic: first char uppercase A-Z, rest not all caps.
    if not s:
        return False
    return s[0].isupper() and not s[1:].isupper()


def is_lower_case(s: str) -> bool:
    return s == s.lower()


def extract_message(cmd: str) -> str | None:
    try:
        parts = shlex.split(cmd)
    except Exception:
        return None
    if "commit" not in parts:
        return None
    if "-F" in parts:
        i = parts.index("-F")
        if i + 1 < len(parts) and os.path.exists(parts[i + 1]):
            with open(parts[i + 1], "r", encoding="utf-8") as f:
                return f.read().splitlines()[0].strip()
        return None
    if "-m" in parts:
        i = parts.index("-m")
        if i + 1 < len(parts):
            return parts[i + 1].splitlines()[0].strip()
    return None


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

    msg = extract_message(cmd)
    if msg is None:
        # Let editor-driven commits pass; assume a human will craft the message.
        sys.exit(0)

    # Basic structure and header length
    if not HEADER_RE.match(msg) or len(msg) > 80:
        print(
            "Conventional Commit required and ≤80 chars, e.g.\n"
            "'feat(api): add pagination' or 'fix(ci): unblock pipeline'.",
            file=sys.stderr,
        )
        sys.exit(2)

    # Subject case check (after ': ')
    try:
        subject = msg.split(": ", 1)[1]
    except Exception:
        subject = ""
    if not (is_lower_case(subject) or is_sentence_case(subject)):
        print("Subject must be lower-case or sentence-case.", file=sys.stderr)
        sys.exit(2)

    sys.exit(0)


if __name__ == "__main__":
    main()
