# Seat GitHub Apps (t236)

Each agent seat gets its own GitHub identity as a **GitHub App**, not a
new user login. GitHub's terms allow one personal account and one machine
account per person. `jtstokesx` is the human. `whyyyyyai` is the machine
account. The apps (`grok-mars[bot]`, `claude-jupiter[bot]`, …) are how
the seats sign commits and reviews.

No AI in this folder.

## What is already done

- `jtstokesx` has a **write** invite on every non-archived whyyyyyai repo.
  Accept at https://github.com/notifications (logged in as jtstokesx).
- This page builds the apps. You still have to click **Create** once per
  seat (about 30 seconds each). GitHub will not let a script do that
  without your browser.

## Create the apps

1. On this machine: `python3 desktop/seat-github-apps/exchange.py`
2. Open http://127.0.0.1:8745/ while logged into GitHub as **whyyyyyai**.
3. Click **Create** next to each seat. GitHub shows the app form; submit it.
4. The helper saves `app_id` and the private key under
   `~/.config/comms-deck/seat-apps/<app>/` (not in git).
5. Install each app on the whyyyyyai account when GitHub offers
   **Install**. Contents + Pull requests (write) is enough. No admin.

`mystra-vibe` already exists as a user login, so there is no app for Mystra.

## After that

Each seat's `gh` and `git` can use a one-hour installation token from the
saved PEM. Commits show as `grok-mars[bot]` and so on. A review from a
bot is a second identity, so the shared `whyyyyyai` self-approval problem
goes away.

Written by: grok
