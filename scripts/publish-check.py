#!/usr/bin/env python3
"""Block commits and pushes that would publish private information.

Checks file contents, file names, commit messages and commit author emails
against two lists:
  * a banned-term list kept OUTSIDE this repo (default ~/.claude/playbook-denylist.txt,
    override with PLAYBOOK_DENYLIST). It names the private things that must never
    appear here, so it is never committed. The check fails closed without it.
  * generic secret patterns (keys, tokens, passwords), defined below.
Binary and document formats a text scan can't see into are blocked unless listed
in scripts/publish-allow.txt.

Usage (wired up by scripts/install-hooks.sh):
  publish-check.py --staged        pre-commit: files staged for this commit
  publish-check.py --msg FILE      commit-msg: the commit message
  publish-check.py --push          pre-push: the whole tree at HEAD, plus the
                                   messages and emails of unpushed commits
  publish-check.py --all           the whole tree at HEAD (manual run)
"""
import os
import re
import subprocess
import sys
from pathlib import Path

DENYLIST = Path(os.environ.get("PLAYBOOK_DENYLIST", Path.home() / ".claude" / "playbook-denylist.txt"))
ALLOWED_EMAIL = re.compile(r"(@users\.noreply\.github\.com|^noreply@github\.com)$", re.I)
BLOCKED_EXT = {".vtt", ".zip", ".7z", ".pptx", ".docx", ".xlsx", ".pdf", ".png", ".jpg", ".jpeg",
               ".gif", ".webp", ".canvas", ".jsonl", ".sqlite", ".db", ".env"}
SECRET_PATTERNS = [
    (r"password\s*[=:]\s*\S{4,}", "password assignment"),
    (r"AccountKey\s*[=:]\s*\S+", "storage account key"),
    (r"\bgh[pousr]_[A-Za-z0-9]{20,}", "GitHub token"),
    (r"\bgithub_pat_[A-Za-z0-9_]{20,}", "GitHub fine-grained token"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "API key or OAuth token"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS access key id"),
    (r"\bxox[abps]-[A-Za-z0-9-]{10,}", "Slack token"),
    (r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}", "JWT"),
    (r"\bclient[_-]?secret\s*[=:]\s*['\"]?[A-Za-z0-9._\-]{8,}", "client secret"),
    (r"\bbearer\s+[A-Za-z0-9._\-]{20,}", "bearer token"),
    (r"://[^/\s:@]{1,64}:[^@\s]{8,}@", "credential in a URL"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
]


def git(*args: str) -> str:
    return subprocess.run(["git", "-c", "core.quotePath=false", *args], capture_output=True,
                          text=True, encoding="utf-8", errors="replace", check=True).stdout


def load_denylist() -> list:
    if not DENYLIST.is_file():
        sys.exit(f"publish-check: banned-term list not found at {DENYLIST}. Failing closed.\n"
                 "Create it (one term per line) or set PLAYBOOK_DENYLIST.")
    rules = []
    for raw in DENYLIST.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("re:"):
            rules.append((re.compile(line[3:], re.I), "banned term (regex)"))
        elif line.startswith("cs:"):
            rules.append((re.compile(rf"(?<![A-Za-z0-9]){re.escape(line[3:])}(?![A-Za-z0-9])"), "banned term"))
        else:
            rules.append((re.compile(rf"(?<![A-Za-z0-9]){re.escape(line)}(?![A-Za-z0-9])", re.I), "banned term"))
    if not rules:
        sys.exit(f"publish-check: {DENYLIST} has no terms. Failing closed.")
    return rules + [(re.compile(p, re.I), name) for p, name in SECRET_PATTERNS]


def allowed_paths() -> set:
    f = Path(git("rev-parse", "--show-toplevel").strip()) / "scripts" / "publish-allow.txt"
    if not f.is_file():
        return set()
    return {l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}


def scan_text(label: str, text: str, rules: list, problems: list) -> None:
    for n, line in enumerate(text.splitlines(), 1):
        for rx, name in rules:
            m = rx.search(line)
            if m:
                # print where and which rule, not the full line (it may hold the secret)
                problems.append(f"{label}:{n}: {name}: '{m.group(0)[:40]}'")


def scan_files(paths: list, read, rules: list, problems: list) -> None:
    allow = allowed_paths()
    for p in paths:
        scan_text(f"(file name) {p}", p, rules, problems)
        if Path(p).suffix.lower() in BLOCKED_EXT and p not in allow:
            problems.append(f"{p}: blocked file type (a text scan can't see inside it); "
                            "add it to scripts/publish-allow.txt only after checking it by hand")
            continue
        scan_text(p, read(p), rules, problems)


def unpushed_commits() -> list:
    try:
        out = git("rev-list", "HEAD", "--not", "--remotes")
    except subprocess.CalledProcessError:
        out = git("rev-list", "HEAD")
    return out.split()


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] not in {"--staged", "--msg", "--push", "--all"}:
        print(__doc__)
        return 2
    mode = sys.argv[1]
    rules = load_denylist()
    problems: list = []

    if mode == "--staged":
        paths = git("diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines()
        scan_files(paths, lambda p: git("show", f":{p}"), rules, problems)
        email = git("config", "user.email").strip()
        if not ALLOWED_EMAIL.search(email):
            problems.append(f"commit email '{email}' is not a GitHub noreply address "
                            "(git config user.email <id>+<user>@users.noreply.github.com)")
    elif mode == "--msg":
        scan_text("commit message", Path(sys.argv[2]).read_text(encoding="utf-8"), rules, problems)
    else:
        paths = git("ls-tree", "-r", "--name-only", "HEAD").splitlines()
        scan_files(paths, lambda p: git("show", f"HEAD:{p}"), rules, problems)
        if mode == "--push":
            for sha in unpushed_commits():
                meta = git("show", "-s", "--format=%ae%n%ce%n%B", sha)
                author, committer, body = meta.split("\n", 2)
                scan_text(f"commit {sha[:8]} message", body, rules, problems)
                for who in (author, committer):
                    if not ALLOWED_EMAIL.search(who):
                        problems.append(f"commit {sha[:8]}: email '{who}' is not a GitHub noreply address")

    if problems:
        print("publish-check: BLOCKED\n  " + "\n  ".join(problems), file=sys.stderr)
        return 1
    print(f"publish-check: clean ({mode[2:]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
