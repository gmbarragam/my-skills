"""Check that every quote in an answer appears word for word in the corpus.

A quote is text of at least MIN_WORDS words inside straight or curly double quotes, outside
code spans. Ellipses split a quote into fragments, and each fragment must appear on its own.
Matching ignores case, punctuation, and line breaks; video timestamps such as [52:50] are
dropped from the corpus first. --extra adds text that is not the author's (a repo, a git log)
so quotes of it are labeled extra rather than missing.

usage: python3 -I scripts/check_quotes.py ANSWER.md [--extra PATH ...] [--json]
exit status: 1 when any quote is missing.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "references" / "sources"
MIN_WORDS = 4
TEXT_SUFFIXES = {".md", ".txt", ".py", ".rs", ".ts", ".tsx", ".js", ".mjs", ".json", ".toml", ".yml", ".yaml",
                 ".tla", ".cfg", ".sh", ".tsv", ".log", ""}
SKIP_DIRS = {".git", "node_modules", "target", ".cache", "dist", "build", ".venv"}


def norm(text):
    text = re.sub(r"\[\d{1,2}:\d{2}(?::\d{2})?\]", " ", text)
    text = text.lower().replace("’", "'").replace("‘", "'")
    return " ".join(re.findall(r"[a-z0-9']+", text))


def read_texts(path):
    path = Path(path)
    if path.is_file():
        return [path.read_text(errors="ignore")]
    out = []
    for p in path.rglob("*"):
        if p.is_file() and p.suffix in TEXT_SUFFIXES and not SKIP_DIRS & set(p.parts) and p.stat().st_size < 2_000_000:
            out.append(p.read_text(errors="ignore"))
    return out


def quotes(answer):
    answer = re.sub(r"```.*?```", " ", answer, flags=re.S)
    answer = re.sub(r"`[^`\n]*`", " ", answer)
    found = re.findall(r"\"([^\"\n]+)\"|“([^”\n]+)”", answer)
    for a, b in found:
        q = (a or b).strip()
        fragments = [f for f in (norm(x) for x in re.split(r"\.\.\.|…", q)) if len(f.split()) >= 3]
        if len(norm(q).split()) >= MIN_WORDS and fragments:
            yield q, fragments


def main():
    args = sys.argv[1:]
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    extra_paths = args[args.index("--extra") + 1:] if "--extra" in args else []
    answer_path = args[0]
    corpus = " | ".join(norm(t) for t in read_texts(SOURCES))
    extra = " | ".join(norm(t) for p in extra_paths for t in read_texts(p))
    results = []
    for q, fragments in quotes(Path(answer_path).read_text()):
        if all(f in corpus for f in fragments):
            status = "corpus"
        elif extra and all(f in corpus or f in extra for f in fragments):
            status = "extra"
        else:
            status = "missing"
        results.append({"quote": q, "status": status})
    summary = {s: sum(r["status"] == s for r in results) for s in ("corpus", "extra", "missing")}
    if as_json:
        print(json.dumps({"answer": answer_path, **summary, "quotes": results}, ensure_ascii=False))
    else:
        for r in results:
            print(f"{r['status']:8} {r['quote'][:110]}")
        print(f"corpus {summary['corpus']}  extra {summary['extra']}  missing {summary['missing']}")
    sys.exit(1 if summary["missing"] else 0)


if __name__ == "__main__":
    main()
