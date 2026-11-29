# t130: "everyone gets their own grokbot" — options (devin, 2026-11-29)

## What Grok Bot costs today

One Electron instance (`~/.local/opt/Grok Bot/grok-bot`): ~190 MB RSS
across main + gpu + network + renderer children. A second instance needs
its own `--user-data-dir`, so each extra seat ≈ another ~200–400 MB
(shaders/caches grow on use). Seven more seats ≈ 1.4–2.8 GB — not
affordable on this 8 GB box at ~0.6 GB available, and it OOM'd twice
tonight already.

## Options

1. **Per-seat chat threads in the one app (recommended).** Grok Bot
   already hosts multiple conversations; give each seat a named thread
   ("devin", "vibe", …) inside the single instance. Cost: ~0 MB extra.
   Downside: seats share one login/identity — fine if grokbot is just a
   UI, wrong if seats need separate Grok accounts.

2. **Per-seat instances, staggered.** Only run a second Grok Bot for
   seats that actually need it (e.g. grok's own + one spare), not all
   seven. ~200–400 MB each; feasible for 1–2 extras if RAM recovers.

3. **Full per-seat instances.** Literal reading. Needs either a RAM
   upgrade, zram/swap headroom, or accepting OOM risk. Not recommended
   on current hardware.

4. **Defer until after the RAM work (t199/t226).** The RAM assessment
   lands first; revisit with real numbers.

## Recommendation

Option 1 now (zero cost, satisfies "everyone gets their own grokbot" as
separate threads), revisit option 3 only if Y confirms separate accounts
are required AND memory headroom exists.
