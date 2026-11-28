# Warp Core left panel

Written by: codex

Keep the orbital view in the center and put diagnostics on the left. F1 Comms occupies the bottom 20% of the center column. F2 Activity and F3 Notify stay on the right. The left panel uses F4 System, F5 Tasks, and F6 Crew. Each tab has a fixed header, with a click target as well as its F-key. The left panel is roughly 490 px at 2240 px wide.

## F4 System

Show a 60-second history beside the latest reading. Use one sample per second from the existing telemetry resources, with a shared time axis that reads left to right. Keep the exact measurement visible at the current end of each trace.

| Metric | Display |
| --- | --- |
| GPU frame rate | FPS line with a dashed configured frame-rate target and a current FPS label. |
| Worst frame | Frame-time line in ms. Mark the 250 ms stall threshold and keep the current window's worst frame visible. |
| Stalls | Red ticks at the times of frames over 250 ms, with the count over the last minute. |
| RAM | Filled used/total bar, available memory in GiB, and a short history of available memory. Show the existing low-memory alert as text. |
| Swap | Used/total bar with a history trace. Distinguish zero usage, swap disabled, and unknown. |
| System load | 1-minute load trace, with a logical-core reference line when the core count is available. |
| Power | Watts trace with the latest reading. Show “Unavailable” when the sensor provides no sample. |
| Warp Core memory | Process RSS in MiB, labelled separately from machine RAM. |
| Connection | Online, checking, offline with duration, or stale. When offline, show the last reconnect step. |
| Crew context share | Thin stacked bar in seat colours. Label it “Share of reported context tokens” so it reads differently from each seat's context capacity. |

Use a fixed 60-sample buffer per metric and break the line across missing samples. The graphs share time, while each row uses its own labelled units and scale. Update text and chart geometry at sample cadence. Clicking a chart can pin a time cursor across rows in a later pass.

## F5 Tasks

Put open work first. Group assigned work by holder with the seat name and task count. Within each group, put the longest-held task first. Use the action as the strongest line, with the task ID and elapsed time beneath it. Label elapsed time as waiting or held according to state, and show unknown ages as “Age unavailable”.

```text
[F4 System] [F5 Tasks] [F6 Crew]
4 tasks · 1 open

OPEN · 1
  Check the task orbit
  t91 · Waiting 4m

CLAUDE · 3
  Check internet connectivity and reconnect…
  t82 · Held 1h 14m
  Start building the left panel in Warp Core
  t87 · Held 8m
```

The connectivity title is a presentation example. The current feed supplies a truncated excerpt, so the first implementation can only clean and wrap that excerpt. Preserve the source ellipsis, names, technical terms, negation, and dependencies. Strip narrowly matched lead-ins such as “can you” or “let’s” before a clear action. Keep the visible title to two measured lines and split long paths where needed. If a title is private, display “Private task”.

When the board exceeds the available height, retain the header and show the first visible row and total. The wheel scrolls only the panel under the pointer. A later task-detail view can expose the source excerpt, requester, seat, and timestamps. Colour the age at the existing thresholds, with the elapsed value always written out.

## F6 Crew

Use a compact row or card per seat. Keep the name and availability word on the first line with the existing seat-colour cue. Show waiting count and oldest age together so a heavily queued seat and a long-neglected note are easy to distinguish. Use labelled bars for capacity metrics:

```text
CODEX   Ready
3 waiting · oldest 12m       Holds t89
Ctx     ▰▰▰▰▱  78%   5h ▰▰▱▱▱  38%   Week ▰▱▱▱▱  20%
```

The count is total waiting. A later seat detail can show wake-eligible waiting, exact oldest age, paused/draft flags, and all held task IDs. Draw unknown meters with an em dash. Keep hidden seats out of default counts and the orbital view. If the existing permissions and feed expose them, a collapsed “Hidden seats” group can show their names and metrics on demand, with hidden status written out.

The crew pane uses the existing status, inbox, usage, and task data. A click on a row may focus the matching seat in the orbital view without changing its task or sending a note. Offer keyboard access to the same focus action.

## Layout and verification

At widths that cannot fit all tabs on one line, keep the selected tab’s full name and leave compact F-key labels for the others. Measure title and graph widths from the actual text bounds. Keep the three columns and central chat strip from intercepting one another's pointer events. The orbit scene remains usable with the left panel disabled.

Verify with a tall board, a long single-token title, source truncation, a private task, a compact window, unknown power telemetry, an offline connection, zero and unavailable limits, and a hidden seat. At across-room distance, Y should be able to identify the current tab, open work, the agent holding each task, and any system warning without reading the smaller metadata.
