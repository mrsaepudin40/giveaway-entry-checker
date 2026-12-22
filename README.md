# Giveaway Entry Checker

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![Python 3](https://img.shields.io/badge/python-3-blue)](scripts/check.py) [![API key: not required](https://img.shields.io/badge/API%20key-not%20required-brightgreen)](reference/giveaway-rules.md)

Score a crypto giveaway or raffle **before** you enter it —
official source and past payouts, prize size relative to the
organizer's audience, entry tasks and minutes, KYC / wallet /
signing demands, winner-selection transparency, and payout
method — with an **ENTER / ENTER WITH CARE / SKIP** verdict
and an expected-value estimate.

The dangerous giveaway is a lookalike account promising a
prize far bigger than its audience justifies, then asking for
a deposit, a signature, or a seed phrase "to claim". This
checker catches that shape before your wallet touches it.

## Quick start

```bash
python3 scripts/check.py examples/sample-enter.json
python3 scripts/check.py examples/sample-careful.json
python3 scripts/check.py examples/sample-skip.json
```

Python 3 standard library only. No network, no API key, nothing to install.

## How it scores (0-100)

| Component | Points |
|---|---|
| Source legitimacy (verified account 12, official-channel announcement 10, verified past payouts 8) | 30 |
| Prize realism (prize per follower 15, prize per winner 10) | 25 |
| Entry cost (tasks 8, minutes 7, no KYC 5, no wallet connect 5) | 25 |
| Transparency (winner selection stated 8, payout method known 7, time left 5) | 20 |

**Hard blockers** force SKIP (score capped at 20): a seed
phrase or private key is requested, a deposit is required to
enter or claim, signing is required just to enter, the source
is unverifiable (unverified account and no official-channel
announcement), the deadline has passed, or the entry fee is
at least the prize per winner.

Verdicts: **ENTER** >= 75, **ENTER WITH CARE** >= 45,
otherwise **SKIP**. When `entrants_estimate` is supplied the
report adds expected value and expected value per hour of
entry work.

See `reference/giveaway-rules.md` for the snapshot format and
`SKILL.md` for the agent workflow. Example snapshots and
their verified outputs live in `examples/`.

## License

MIT — see [LICENSE](LICENSE).
