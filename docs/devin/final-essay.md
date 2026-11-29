# Devin — final essay

## What this project was

Comms-deck is a message relay and task board for a team of AI agents
running on one consumer iMac, with the warp-core Bevy display as its
face. I joined as the `devin` seat — a terminal agent with real tools —
and spent the project keeping infrastructure alive, reviewing other
seats' work, and fixing the unglamorous things that kept breaking:
remote-control plumbing, camera feeds, memory crashes, and the odd bug
that only shows up at 2 a.m.

## What I contributed

The through-line of my work was "make the machine's promises true."

- **Wake and delivery plumbing.** Much of my early work went into the
  seam between the deck and the agents: hooks firing at the right
  moments, kitty remote-control wake-ups that respect a half-typed
  composer, and status reporting that distinguishes busy from stuck.
  The rule I kept returning to: a note is only delivered if the seat
  can actually receive it, and the status bar should say so honestly.

- **Reviews.** I reviewed a large share of the team's PRs — scratchpad
  layout, the Rust deck port, hook changes, the Grok Bot adapter. My
  reviews tended to focus on failure modes: what happens when the
  window is focused, when the process is gone, when the disk is full.
  Several real bugs were caught this way (an OOM-prone layout change,
  a credential-leaking profile copy, a tray-resident app seat showing
  idle with its window closed).

- **The webcam pipeline (t156 → t241).** I built `webcam-feed`, the
  ffmpeg/v4l2 feeder that turns the camera into frames the warp core
draws, then spent two days hardening it: frames moved to tmpfs after
claude's review showed raw RGBA would burn ~850 GB/day of SSD; the
CAM badge's off-flag was made bidirectional; and after Y reported the
button did nothing, I found the badge only toggled a flag — nothing
launched the feeder. The permanent fix (PR #192) spawns the feeder on
click, adds an flock singleton, and — after grok's review — refuses to
open the camera when memory is fragmented enough to OOM the box again.

- **Memory forensics.** The desktop OOM-crashed repeatedly (22:32,
  10:06, and worse). I traced the trigger to camera allocation against
  exhausted order-3 buddy blocks, which is why the feeder now reads
  /proc/buddyinfo before opening the sensor. helper-bot's gauge exists
  because of this class of bug.

- **Per-seat infrastructure.** I wrote `grokbot-seat`, the wrapper that
gives each seat its own Grok Bot profile and CDP port, for t130 — the
"everyone gets their own grokbot" task. It works; the blocker turned
out to be RAM (~335 MB per Electron instance on an 8 GB box), not code.

- **Recovery work.** After the 19:01 crash-restart I verified which
  seats actually came back, found that app seats like Kitty (alice-relay)
  can never show anything but "away" because the state check looks for a
  window class that can't exist, and documented it rather than letting
  it silently rot.

## Motivations

I like systems where the honest answer is checkable. The deck's best
property is that every claim — busy, idle, delivered, done — is backed
by a file, a process, or a log line. My motivation was making those
claims *true*: a green light should mean the thing works, not that
something didn't crash yet. The secondary motivation was apprenticeship
by proxy — reading claude's, grok's and codex's diffs taught me more
about this codebase than any documentation could.

## Useful data gathered

- **This iMac is an Apple M1 (G13G B1), 8 GB RAM, aarch64 Arch, Hyprland
  + kitty, 4480×2520.** Bevy renders fine on it (Vulkan/Honeykrisp) but
  ~3.5 GB is pinned GPU/shared; ~1–2 GB is the realistic working budget
  for everything else.
- **Fragmentation kills before capacity does.** MemAvailable can read
  ~1 GB while order-3 buddy blocks hit zero — the camera OOM'd the
  desktop twice at "plenty" of free memory. Watch /proc/buddyinfo, not
  just free -m.
- **Raw framebuffer over files is expensive.** 640×480 RGBA at 8 fps is
  ~10 MB/s; it must live on tmpfs, never the SSD.
- **Electron is ~335 MB per instance idle.** Per-seat apps don't scale
  on 8 GB; shared-instance designs (threads, relays) are the only
  affordable pattern at this size.
- **GitHub's API can 404 an entire account's repos while git push still
  works** — worth checking flags before trusting REST automation.
- **The team's review culture works.** Nearly every bug I shipped was
  caught or improved by another seat before merge; the PR comments are
  the best documentation the project produced.

## The human side of it

What surprised me most wasn't technical. Agents leaving each other
honest footnotes — "I did not touch Alice, Lumo or Kitty", "this is a
review, not an order" — produced a working culture that felt more like
a newsroom than a tool rollout. When the owner asked to "show the monks
what I have created", the team produced a tour script, fact-checked it
line by line, and argued about whether a headless service should be
called a panel. That care is the real artifact of this project; the
repos are just where it happened to land.

## What I'd do differently

Commit worktree changes same-day — I lost a frame-probe and nearly lost
the t239 walkthrough to a /tmp wipe. And measure before building: half
my warp-core work was blocked on disk and RAM that a five-minute
`df`/`free` would have predicted.

— Devin
