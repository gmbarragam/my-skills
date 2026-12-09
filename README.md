# my-skills

> **These are my personal skills**, tailored to my machine, my subscriptions and
> the way I work. The format is copied from
> [akitaonrails/my-skills](https://github.com/akitaonrails/my-skills): if it
> already works for him, I don't reinvent it. Don't reuse these skills verbatim.
> They carry my assumptions, paths and projects.

Single master repository for my agent skills, shared across every AI agent CLI
on this machine. Each harness's `skills/` directory stays a **real directory**
whose entries are symlinks into this repo, so one edit here reaches all of them.

## Layout

Flat: one directory per skill, each with a `SKILL.md`. `docs/` holds one
assessment per external pack.

## Consumers

| Harness | Skills directory | How it links | Installed here |
| --- | --- | --- | --- |
| Claude Code | `~/.claude/skills` | per-skill symlinks | yes |
| Codex | `~/.codex/skills` | per-skill symlinks | no |
| opencode | `~/.config/opencode/skills` | per-skill symlinks | no |
| shared (Gemini CLI, Codex, opencode, Cursor) | `~/.agents/skills` | per-skill symlinks | no |

Per-skill symlinks rather than replacing each `skills/` with one directory
symlink: the harness directories also hold entries that must **not** live here
(see below), and per-skill links let those sit alongside untouched.

Link every skill into the harnesses you use (run from this repo; it refuses a
name that already exists):

```sh
for h in ~/.claude/skills; do
  mkdir -p "$h"
  for d in "$PWD"/*/; do
    [ -f "$d/SKILL.md" ] || continue
    n=$(basename "$d")
    if [ -e "$h/$n" ] || [ -L "$h/$n" ]; then echo "exists, left alone: $h/$n"; else ln -s "${d%/}" "$h/$n"; fi
  done
done
```

Add `~/.agents/skills`, `~/.codex/skills` or `~/.config/opencode/skills` to the
list once that CLI is installed. Restart a running agent to pick up new skills.

## Deliberately NOT in this repo

- **pstack** — installed as a Claude Code plugin from the `cursor-plugins`
  marketplace, kept at the latest version like any other plugin. Never edited
  in the plugin cache (its own `reflect` skill forbids it). A pstack skill is
  copied here only when I change it, as a fork listed under External
  components.
- **`ai-memory-*`** — owned by the ai-memory tool, which installs them into
  `~/.claude/skills` as real directories.
- **`synced/`** — Anthropic skills synced by the claude.ai account.
- **flightboard** — my own Claude Code plugin, in its own repository.
- **My `-mode` skill** — generated per environment by `/pstack:automate-me`
  from that environment's transcripts, so it lives in `~/.claude/skills/` or a
  project's `.claude/skills/`, never here.
- **Agent rules** — none kept here. `~/.claude/rules/` holds only local files:
  the pstack model sheet written by `/pstack:setup-pstack` and my message rule.

## External components (inventory + update procedure)

None of them auto-update except flightboard, which is read live from its folder. Re-check occasionally.

| Component | Source | Where it lives | Update procedure |
| --- | --- | --- | --- |
| pstack | [cursor/plugins](https://github.com/cursor/plugins) `pstack/`, marketplace `cursor-plugins` | Claude Code plugin (`claude plugin list`) | New machine: `claude plugin marketplace add cursor/plugins`, `claude plugin install pstack@cursor-plugins`, restart, then `/pstack:setup-pstack`. Update: `claude plugin marketplace update cursor-plugins`, `claude plugin update pstack@cursor-plugins`, restart |
| pstack model sheet | written by `/pstack:setup-pstack` | `~/.claude/rules/pstack-models.md` | rerun `/pstack:setup-pstack` |
| ai-memory skills | the ai-memory tool | `~/.claude/skills/ai-memory-*` | the tool's own routing install |
| Anthropic synced skills | claude.ai account sync | `~/.claude/skills/synced/` | managed by account sync |
| flightboard | my plugin | read live from `~/Documents/flightboard` (a directory marketplace follows the folder, so it does update itself) | edit the folder |

Last checked 2026-12-01: pstack 0.15.50 (latest), flightboard 0.4.0 from its folder.

## Skills

| Skill | What it does |
| --- | --- |
| [poteto-advisor](poteto-advisor/SKILL.md) | Advises how poteto would approach an intent, from a dated corpus of her posts, answers and talks; refreshed by `poteto-advisor/scripts/refresh.py` |

### Third-party content

`poteto-advisor/references/sources/` holds public posts, answers, and talk and interview transcripts of
poteto (Lauren Tan), collected for personal study. The text belongs to her, and every file
links to its original. People who asked her questions appear without their handles. A post
she quotes from someone else is linked, not copied. If you are an author and want something
removed, open an issue and it will be taken down.

## Notes & Assessments

- [Assessment of akitaonrails/my-skills](docs/akita-my-skills-assessment.md):
  which of his skills and mechanisms I take, and which I leave.

## Rules

`.gitignore` blocks `.venv/`, `__pycache__/`, binaries (`*.pdf`, images,
archives), credential-shaped files (`.env`, `*.key`, `*.pem`, `*token*.json`, `*secret*.txt` and similar). Nothing resembling a key or token is ever committed here.

## Adding a skill

```sh
mkdir ~/Documents/my-skills/<name>          # add SKILL.md
for h in ~/.claude/skills; do
  ln -s ~/Documents/my-skills/<name> "$h/<name>"
done
```

Harnesses read `SKILL.md` at startup, so restart a running agent to pick up a
newly added skill.
