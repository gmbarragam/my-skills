# Ladder model

The guards in SKILL.md step 7, checked with TLC. Regenerate the chart into a new folder:

```sh
TLA2TOOLS=<path>/tla2tools.jar JAVA=<path>/java \
  "${CLAUDE_CONFIG_DIR:-$HOME/.claude}"/plugins/cache/cursor-plugins/pstack/*/skills/statechart/scripts/statechart \
  Ladder.tla --config Ladder.cfg --view view.mjs --out <new-dir>
```

Without the three guards, TLC finds three paths to auto-merge on a broken base or with high reverts.
