"""Rebuild the poteto-advisor corpus from the primary sources listed in sources.tsv.

For each post: its text, its thread by the same author, any article body, and every reply
the post's author wrote under it, paired with the message it answers. Other people's
replies are kept only as the question an author reply answers. For each video: the
English auto captions as timestamped text (needs yt-dlp; set YTDLP to its path).

Only the author's own words are copied. Posts by anyone else are skipped, a post the author
quotes is linked rather than copied, and the questions under a post lose every @handle but
the author's.

Raw API pages are cached in scripts/.cache so a rerun only refetches what is missing;
pass --fresh to ignore the cache. Writes references/sources/*.md and references/INDEX.md.

usage: python3 -I scripts/refresh.py [--fresh] [--only <id>...]
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import textwrap
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "scripts" / ".cache"
OUT = ROOT / "references" / "sources"
API = "https://api.fxtwitter.com/2/conversation/"
FRESH = "--fresh" in sys.argv
SUBTHREADS = 150  # per post: open only the most-replied-to comments, where the author's answers sit
TOPICS = ["verification", "lint", "type", "test", "review", "loop", "merge", "trust", "prompt", "skill",
          "plan", "prototype", "architecture", "factory", "routine", "cost", "formal", "correct", "empirical", "satire"]


def get(status_id, cursor=None):
    key = CACHE / f"{status_id}-{hashlib.sha1(cursor.encode()).hexdigest()[:16] if cursor else 0}.json"
    if key.exists() and not FRESH:
        return json.loads(key.read_text())
    url = API + status_id + ("?cursor=" + urllib.parse.quote(cursor) if cursor else "")
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "poteto-advisor-refresh"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = json.load(r)
            key.write_text(json.dumps(data))
            time.sleep(0.6)
            return data
        except Exception as e:
            print(f"  retry {status_id} {attempt}: {e}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    return None


def replies(status_id, max_pages):
    cursor, seen = None, set()
    for _ in range(max_pages):
        d = get(status_id, cursor)
        if not d:
            return
        new = [r for r in d.get("replies") or [] if r["id"] not in seen]
        for r in new:
            seen.add(r["id"])
            yield r
        cursor = (d.get("cursor") or {}).get("bottom")
        if not new or not cursor:
            return


AUTHOR = "poteto"


def anon(text):
    return re.sub(rf"@(?!{AUTHOR}\b)\w+", "@someone", text)


def clean(text):
    return re.sub(r"^(@\w+\s*)+", "", text or "").strip()


def who(s):
    return (s.get("author") or {}).get("screen_name") or "?"


def date(s):
    ts = s.get("created_timestamp")
    return time.strftime("%Y-%m-%d", time.gmtime(ts)) if ts else "unknown"


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")[:48] or "untitled"


def build_post(status_id, note):
    d = get(status_id)
    s = (d or {}).get("status")
    if not s:
        print(f"  {status_id}: unreadable", file=sys.stderr)
        return None
    author = who(s)
    if author != AUTHOR:
        print(f"  {status_id}: by @{author}, not @{AUTHOR}; skipped", file=sys.stderr)
        return None
    url = f"https://x.com/{author}/status/{status_id}"
    lines = [f"# {note}", "", f"- author: @{author}", f"- date: {date(s)}", f"- url: {url}",
             f"- likes: {s.get('likes')}, replies: {s.get('replies')}", "", "## Post", "", s.get("text") or ""]
    q = s.get("quote")
    if q:
        if who(q) == AUTHOR:
            lines += ["", f"> quoting @{AUTHOR}: " + (q.get("text") or "").replace("\n", "\n> ")]
        else:
            lines += ["", f"> quotes a post by someone else: {q.get('url')}"]
    for t in d.get("thread") or []:
        if t.get("id") != status_id and who(t) == author:
            lines += ["", "## Thread", "", t.get("text") or ""]
    article = s.get("article") or {}
    if article:
        lines += ["", f"## Article: {article.get('title')}", ""]
        for b in (article.get("content") or {}).get("blocks", []):
            text = b.get("text", "")
            if text.strip():
                lines.append(("- " if "list" in b.get("type", "") else "") + text)

    qa = []
    top = list(replies(status_id, max_pages=40))
    for r in top:
        if who(r) == author:
            qa.append(("(the post)", r))
    asked = sorted((r for r in top if (r.get("replies") or 0) and who(r) != author),
                   key=lambda r: r.get("replies") or 0, reverse=True)[:SUBTHREADS]
    for r in asked:
        sub = list(replies(r["id"], max_pages=4))
        by_id = {x["id"]: x for x in sub}
        for x in sub:
            if who(x) == author:
                parent = by_id.get(x.get("replying_to_status")) or r
                qa.append((anon(clean(parent.get("text"))), x))
    best = {}
    for question, answer in qa:
        if answer["id"] not in best or best[answer["id"]][0] == "(the post)":
            best[answer["id"]] = (question, answer)
    qa = list(best.values())
    if qa:
        lines += ["", f"## Q&A by @{author}", ""]
        for question, answer in qa:
            lines += [f"- Q: {question}", f"  A ({answer.get('likes')} likes): {clean(answer.get('text'))}", ""]
    name = f"{date(s)}-{slug(note)}.md"
    body = "\n".join(lines).rstrip() + "\n"
    (OUT / name).write_text(body)
    return name, date(s), note, url, len(qa), topics(body)


def build_manual(status_id, note):
    for f in sorted(OUT.glob("*.md")):
        body = f.read_text()
        if f"/status/{status_id}\n" in body:
            day = re.search(r"^- date: (\S+)", body, re.M).group(1)
            url = re.search(r"^- url: (\S+)", body, re.M).group(1)
            return f.name, day, note, url, body.count("\n- Q: "), topics(body)
    print(f"  {status_id}: no hand-written file in {OUT}", file=sys.stderr)
    return None


def topics(body):
    low = body.lower().replace("link rule", "lint rule")
    return ", ".join(t for t in TOPICS if t in low)


def vtt_to_text(path):
    out, last, stamp, mark = [], "", None, -999
    for line in path.read_text().splitlines():
        line = line.strip()
        m = re.match(r"(\d+):(\d+):(\d+)\.\d+ -->", line)
        if m:
            stamp = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
            continue
        if not line or line.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()
        if not line or line == last:
            continue
        last = line
        if stamp is not None and stamp - mark >= 60:
            out.append(f"\n\n[{stamp // 60:02d}:{stamp % 60:02d}]")
            mark = stamp
        out.append(line)
    text = " ".join(out).replace("&gt;", ">").strip()
    return "\n".join("\n".join(textwrap.wrap(p, 160)) for p in text.split("\n"))


def build_video(video_id, note):
    ytdlp = os.environ.get("YTDLP", "yt-dlp")
    vtt = CACHE / f"{video_id}.en-orig.vtt"
    if not vtt.exists() or FRESH:
        cmd = [ytdlp, "--skip-download", "--write-auto-subs", "--sub-langs", "en-orig", "--sub-format", "vtt",
               "-o", str(CACHE / "%(id)s.%(ext)s"), "--", f"https://www.youtube.com/watch?v={video_id}"]
        try:
            subprocess.run(cmd, check=False, capture_output=True, timeout=300)
        except FileNotFoundError:
            print(f"  {video_id}: yt-dlp not found; set YTDLP to its path", file=sys.stderr)
            return None
    if not vtt.exists():
        print(f"  {video_id}: no captions downloaded", file=sys.stderr)
        return None
    day = re.search(r"\d{4}-\d{2}-\d{2}", note)
    day = day.group(0) if day else "unknown"
    url = f"https://www.youtube.com/watch?v={video_id}"
    body = vtt_to_text(vtt)
    name = f"{day}-{slug(note)}.md"
    (OUT / name).write_text(f"# {note}\n\n- date: {day}\n- url: {url}\n- auto captions: poteto is often spelled potato, pstack as P stack, lint as link\n\n## Transcript\n\n{body}\n")
    return name, day, note, url, 0, topics(body)


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[sys.argv.index("--only") + 1:]) if "--only" in sys.argv else None
    rows = []
    for line in (ROOT / "sources.tsv").read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        kind, sid, note = line.split("\t", 2)
        if only and sid not in only:
            continue
        print(f"{kind} {sid} {note}", file=sys.stderr)
        build = {"post": build_post, "manual": build_manual, "video": build_video}[kind]
        built = build(sid, note)
        if built:
            rows.append(built)
    if only:
        return
    rows.sort(key=lambda r: r[1], reverse=True)
    index = ["# Sources, newest first", "", f"Built {time.strftime('%Y-%m-%d')} by scripts/refresh.py from sources.tsv.", "",
             "| date | source | author Q&A | topics | file |", "|---|---|---|---|---|"]
    index += [f"| {d} | [{n}]({u}) | {qa} | {tp} | sources/{f} |" for f, d, n, u, qa, tp in rows]
    (ROOT / "references" / "INDEX.md").write_text("\n".join(index) + "\n")


if __name__ == "__main__":
    main()
