---
name: giveaway-entry-checker
description: Score a crypto giveaway or raffle before entering — official source, past payouts, prize size relative to the organizer's audience, entry tasks and minutes, KYC/wallet/signing demands, winner-selection transparency, and payout method — with an ENTER, ENTER WITH CARE, or SKIP verdict plus expected value. No network, no API key.
summary: Check whether a giveaway is real, free, and worth your minutes before you enter it.
version: 1.0.0
tags: [giveaway, raffle, airdrop, scam-screen, free-task, expected-value]
keywords: [giveaway scam check, fake giveaway, raffle expected value, deposit to claim scam, impersonator giveaway]
use_cases:
  - Decide whether a giveaway or raffle is worth entering
  - Catch deposit-to-claim and seed-phrase giveaway scams
  - Compare prize realism against the organizer's audience size
  - Estimate expected value per hour of entry tasks
docs_url: https://github.com/mrsaepudin40/giveaway-entry-checker
---

# Giveaway Entry Checker

Score a crypto giveaway or raffle **before** entering: source
legitimacy, prize realism against the organizer's audience,
entry cost in tasks and minutes, KYC/wallet/signing demands,
winner-selection transparency, and payout method — scored 0 to
100, verdict **ENTER**, **ENTER WITH CARE**, or **SKIP**, with
expected value when you can estimate the entrant count.

Use on every giveaway found in a feed, DM, or channel post.
Do NOT use it as proof a giveaway will pay: it scores a
snapshot you supply, it does not verify the organizer's
identity or watch the winner announcement for you.

## What this skill does NOT do

It never connects a wallet, follows, reposts, or enters
anything. The agent first verifies the announcement on the
organizer's official channel (impersonator accounts are the
standard bait), reads the entry requirements exactly as
written, and only then scores the snapshot. Any hard blocker
means SKIP, whatever the prize promises.

## Requirements

Python 3, terminal, read/write access. No network, no API
key, nothing to install. `scripts/check.py` is standard
library only.

## Workflow

### 1. Verify the source and build the snapshot
From the announcement post and the organizer's official
channel, build one JSON object per
`reference/giveaway-rules.md`: `giveaway_name`, `organizer`,
`official_account_verified`, `announced_on_official_channel`,
`past_payouts_verified`, `prize_usd`, `winners_count`,
`organizer_followers`, `entry_fee_usd`, `requires_deposit`,
`requires_seed_phrase`, `requires_kyc`,
`requires_wallet_connect`, `requires_signing`,
`entry_tasks_count`, `entry_minutes`, `deadline_hours_left`,
`winner_selection_transparent`, `payout_method_known`, and
optional `entrants_estimate`.

### 2. Run the checker
`python3 scripts/check.py examples/sample-enter.json`

### 3. Act on the verdict
ENTER: do the free tasks, then watch for the winner
announcement on the official channel. ENTER WITH CARE: enter
only with a burner/empty wallet if a connect is required, and
only if the expected value per hour beats your other free
tasks. SKIP: do not enter, do not connect, do not deposit;
any hard blocker means SKIP regardless of score.

## Examples
`examples/sample-enter.json`, `sample-careful.json`, and
`sample-skip.json`, each with its verified
`sample-report-*.json` output.
