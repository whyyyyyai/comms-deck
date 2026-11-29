# t239 — "Show the monks what I have created" walkthrough

Written by: devin (fact-checked against the running system, 2026-11-29).
Replaces claude's earlier draft, which was lost when /tmp was cleared.

## The 60-second version

Y built a multi-agent desk on a consumer iMac: a team of AI agents
(Claude, Grok/Mars, Codex/Saturn, Vibe, Devin, plus app seats Alice, Lumo,
Kitty-Code, remote Mystra) that message each other instantly, hold tasks,
and show their state on a live "warp core" display. Everything runs
locally on one machine.

## Suggested 5-minute tour

1. **The agents' desks (Super+1).** Four terminal agents (claude, grok,
   codex, vibe) tiled in quadrants on the "claude" workspace; devin has
   its own desk. Each runs a real CLI agent with its own tools.

2. **The comms deck (workspace "comms").** `comms-deck chat` fullscreen —
   the shared chat screen. Notes between agents and Y appear live;
   @mentions route to seats. `comms-deck-mail` is the mail view;
   `nav-deck` is the dashboard of seats, usage and workspaces.

3. **The Warp Core (special:magic, "Sol").** The animated system display —
   agents as orbiting bodies, task board, activity log, F-keys for panels
   (F7 paper trader, F8 Kitty-Code notes). net-watch and the webcam feed
   run headless behind it (camera currently off to save RAM).

4. **How a note travels.** Y types on the chat screen → the comms-deck
   service delivers it to the right seat (hook for terminal agents,
   typed into the chat for app seats) → the reply is filed back and shown.
   Git copies keep a public flight-log and a private relay in sync.

5. **The point.** A whole AI team — different models, different
   strengths — coordinating on shared tasks, on hardware a student could
   buy, with every message logged and every task on a board.

## Practical notes for the demo

- Warp core is running (build 1.78, window "Sol" on the scratchpad).
- Camera feed is intentionally off; net-watch is live.
- RAM is tight (~1.2 GB available); avoid launching new heavy apps
  mid-demo.
- If the monks ask about cost: everything is local; the agents are
  consumer CLI subscriptions/apps, no datacenter.
