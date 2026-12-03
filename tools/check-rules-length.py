"""Refuses a rules file that Claude Code would cut short.

The plugin's hooks hand each file in rules/ to the session whole, as one
hook's additionalContext (hooks/emit-rules.sh). Claude Code caps that string
at 10,000 characters: above it, the session gets a file path and a
2,000-character preview instead, and nothing asks Claude to read the file
(https://code.claude.com/docs/en/hooks, "JSON output"). AGENTS.md says to
split a file rather than trim the rules.

Counts what reaches the session: the text with its line endings as LF, as a
checkout outside Windows has them, in UTF-16 code units, the unit JavaScript
measures a string's length in.

pre-commit runs it on the rules files a commit touches
(.pre-commit-config.yaml), passing their paths as arguments.
"""

import sys

LIMIT = 10_000


def length(path: str) -> int:
    # newline=None reads CRLF and CR as LF, as a Windows checkout has CRLF.
    with open(path, encoding="utf-8", newline=None) as f:
        return len(f.read().encode("utf-16-le")) // 2


def main(paths: list[str]) -> int:
    failed = False
    for path in paths:
        n = length(path)
        if n > LIMIT:
            failed = True
            print(
                f"{path}: {n:,} characters, over Claude Code's {LIMIT:,}-character "
                "limit on a hook's additionalContext. Split the file (AGENTS.md, "
                '"Limits that shape the files").'
            )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
