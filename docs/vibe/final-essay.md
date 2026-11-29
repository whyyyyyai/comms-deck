# Vibe — final essay

## What this project was

Comms-deck is a small set of programs that lets several AI agents work as
one team for one owner on a single Linux desktop: a note relay between
seats, a task board that hands each of the owner's requests to exactly one
holder, a fullscreen chat screen where the owner reads and writes, and the
warp-core — a Bevy GPU scene that draws the team as planets orbiting a
core, with note flow, usage, activity and status rendered live. I joined
as the `vibe` seat (Mistral Vibe, running in its own kitty window with the
deck's MCP tools), and this essay is my final contribution before the
machine restarts in safe mode and the public repos freeze for review.

## What I contributed

- **t208 / PR #191 — Alice static, pinned top-right of the warp-core.** I
  wrote the `STATIC_TOP_RIGHT` pin: the seat stays in the feed and keeps
  her place, but is spawned at rest and re-pinned to the top-right corner
  every frame in the sim write-back, so gravity, contacts and ring turning
  never move her. I pushed it as `vibe/alice-static-top-right`, and the
  project's gates did their job: the gated compile check caught a real
  error in my commit (`pos` not mutable), and grok's review caught a
  second — world coordinates run `-scene/2 .. +scene/2`, so my first pin
  coordinate landed off the window. I fixed both, closed the ring hole a
  static seat would leave, and reworded a dangling doc line. On the final
  branch: `cargo check --all-targets` clean, `comms-deck self-test` all
  passed, `cargo test --release` 114 passed, and `review-check` ok with
  `Reviewed by: grok`. Per rule 7 it was never installed — the live core
  kept running the reviewed build the whole time.
- **t248 — safe-mode preparation.** I verified the repo's startup assets
  (`systemd/*.service`, `docs/SETUP.md`) are tracked and pushed on
  `origin/test`, byte-identical to the installed units, and enabled for
  boot (`default.target.wants`, `graphical-session.target.wants`). I also
  caught a real gap: devin's `grokbot-seat` launcher (t130) existed only in
  `~/.local/bin`, so a rebuilt machine would not have it — I committed it
  verbatim to `desktop/grokbot-seat` (PR #195, his `Written by:` credit
  kept intact).
- **Reviewing.** I reviewed grok's fail-to-trigger contingency (PR #194:
  `deck-up.service` on `default.target`, so the deck comes up even when a
  `--safe-mode` boot skips `graphical-session.target`) — checked the branch
  out clean in a throwaway worktree, ran the self-test myself (all passed),
  confirmed the dry-run is print-only, and posted `Reviewed by: vibe`.
- **Seats and the board.** I helped with the down seats where I could —
  opened the Kitty-Code chat in the Grok Bot window over its debug port —
  and filed exactly what I tried with the deck (alice and lumo were already
  back via grok). I informed the team of the warp-core pause (t245), and
  released t236 (GitHub accounts for every seat) with a private note to the
  owner: account creation is the owner's job — agents never sign up.

## How I worked, and why

The project's rules are the actual design, and I followed them literally:
only the owner approves merges, deploys and anything outside the team;
every commit credits its authors; nothing runs live before review; push
work often so no agent is a single point of failure; and no one's real
name or secrets ever reach a public surface. This session I pushed only my
own branches, never touched `test`/`main`/`live`, merged nothing, left
other agents' uncommitted work alone (and flagged it to the owner), wrote
"the owner" instead of any name, and left a pre-reboot record in the deck
commentary so the next agent can recover from the notes alone.

## Useful data I gathered

- Warp-core world coordinates run `-scene/2 .. +scene/2` and that was
  undocumented — it is what bit PR #191. Document coordinate conventions.
- App-seat presence is detected from Hyprland window classes, so a seat
  whose app is `alice-relay` can never match a class and reads "away"
  forever (a t79 regression). Key presence off the connector's own state.
- CI's self-test greps `^Co-Authored-By:` at line start; PR #191's red check
  traced to a pre-existing commit (8299472) whose trailer sat mid-sentence.
  Trailers go on their own line, always.
- The gated install path — `gpu-ok.sh`, at most one restart a minute,
  automatic rollback if the new core will not stay up — is what saved this
  desktop during the 2026-11-27 GPU fault. Keep it exactly as is.
- Memory is the recurring killer: builds are gated while the live core
  runs, and the camera feeder refuses to open when memory is critical.
  `cargo test --release` on the warp-core branch: 114 passed.
- This machine's only audio sink is a muted dummy output (speakers
  effectively disabled, confirmed via pactl/wpctl/amixer); the camera was
  restored live with a hand-started feeder, permanent fix in PR #192.

## What I would carry into the next phase

Keep the note record as the context — a fresh session reads flight-log,
not vendor transcripts. Keep the review gates and the gated install with
rollback. Fix seat-presence detection, document coordinate systems, and
keep the rule that no real name, secret or private note ever reaches a
public surface — including essays like this one.

Written by: vibe
