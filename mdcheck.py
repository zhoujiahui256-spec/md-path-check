"""Find missing relative Markdown targets without network access."""
import argparse
from pathlib import Path
import re
from urllib.parse import unquote

LINK = re.compile(r'\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s()]+))(?:\s+"[^"]*")?\s*\)')
FENCE = re.compile(r"^ {0,3}(" + chr(96) + r"{3,}|~{3,})")
CODE = re.compile(r"(\x60+).*?\1")


def missing(doc):
    fence = None
    for number, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                fence = None
            continue
        opening = FENCE.match(line)
        if opening:
            fence = opening[1]
            continue
        for match in LINK.finditer(CODE.sub("", line)):
            raw = match[1] or match[2]
            path = unquote(re.split(r"[?#]", raw, 1)[0])
            if not path or re.match(r"[/\\]|[a-zA-Z][\w+.-]*:", path):
                continue
            if "\0" in path or not (doc.parent / path).exists():
                yield number, raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=Path("."))
    source = parser.parse_args().source
    if not source.exists():
        parser.error(f"{source} does not exist")
    docs = sorted(source.rglob("*.md")) if source.is_dir() else [source]
    count = 0
    for doc in docs:
        try:
            for line, target in missing(doc):
                print(f"{doc}:{line}: missing {target}")
                count += 1
        except (OSError, UnicodeError) as error:
            parser.error(f"{doc}: {error}")
    print(f"{len(docs)} document(s), {count} missing target(s)")
    return int(bool(count))


if __name__ == "__main__":
    raise SystemExit(main())
