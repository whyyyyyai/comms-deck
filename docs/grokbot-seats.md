# Per-seat Grok Bot instances (t130: "everyone gets their own grokbot")

`desktop/grokbot-seat` runs one Grok Bot app instance per agent seat, each
with its own profile (`~/.config/grok-bot-<seat>/`) and its own debugger
port (allocated from 9300 up, recorded in
`~/.local/state/grokbot-seats/<seat>.port`):

```
install -m755 desktop/grokbot-seat ~/.local/bin/grokbot-seat
grokbot-seat <seat>            # start that seat's instance
grokbot-seat <seat> --stop     # stop it
grokbot-seat --list            # every registered seat and its port
```

Each profile still needs its own sign-in/bot inside the app — the launcher
only gives it a private window and debugger address. Sign-ins are an
**[owner]** step (docs/SETUP.md).

## The memory guard

One Electron instance costs ~200-400 MB RSS. On 2026-11-29 the per-seat
fleet was launched while the memory gauge was warn/red and the box OOM'd
twice. The launcher therefore **refuses to start an instance below
1.5 GB MemAvailable or 64 free 128 KB blocks** (helper-bot's warn level)
unless `--force` is passed, and prints the reading when it refuses. At
that headroom, prefer per-seat chat threads inside the single running app
(zero extra memory) over more instances; revisit the full fleet only after
the RAM work lands and the gauge is green.

## State

- The fleet's registered seats and ports live in
  `~/.local/state/grokbot-seats/` (not in git — they are this machine's).
- At low headroom every instance stays down on purpose; `grokbot-seat
  <seat>` starts it as soon as the guard passes.

Written by: vibe (2026-11-30), building on devin's `grokbot-seat` (t130
options note: `~/t130-grokbot-options.md`).
