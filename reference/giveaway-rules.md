# Giveaway rules — snapshot format and scoring

No API key, no network: the agent verifies the announcement
on the organizer's official channel first, then scores one
JSON snapshot with `scripts/check.py`.

## Snapshot fields

| Field | Type | Meaning |
|---|---|---|
| `giveaway_name` | string | Name as announced |
| `organizer` | string | Who runs it, as identified by you |
| `official_account_verified` | bool | The announcing account is the organizer's real, verified account (not a lookalike) |
| `announced_on_official_channel` | bool | The same giveaway is announced on the organizer's official site/channel |
| `past_payouts_verified` | bool | Earlier winners were announced and payouts are checkable |
| `prize_usd` | number | Total prize pool in USD |
| `winners_count` | int >= 1 | Number of winners |
| `organizer_followers` | int | Audience size of the announcing account |
| `entry_fee_usd` | number | Any fee paid to enter (0 if free) |
| `requires_deposit` | bool | A deposit is required to enter or to claim |
| `requires_seed_phrase` | bool | Seed phrase / private key is requested anywhere in the flow |
| `requires_kyc` | bool | Identity verification is required |
| `requires_wallet_connect` | bool | A wallet must be connected to enter |
| `requires_signing` | bool | A transaction or message must be signed just to enter |
| `entry_tasks_count` | int | Follow/repost/tag/join tasks required |
| `entry_minutes` | number | Honest minutes to complete all entry tasks |
| `deadline_hours_left` | number | Hours until entries close (<= 0 = over) |
| `winner_selection_transparent` | bool | Selection method and announcement place/time are stated |
| `payout_method_known` | bool | How and when winners get paid is stated |
| `entrants_estimate` | int or null | Optional: expected total entrants, for expected value |

## Scoring (0-100)

- **Source legitimacy (30):** verified official account 12,
  announced on an official channel 10, verified past payouts 8.
- **Prize realism (25):** prize per follower — <= $0.01: 15,
  <= $0.05: 12, <= $0.25: 8, <= $1: 4, above: 0. Prize per
  winner — >= $100: 10, >= $25: 8, >= $10: 6, >= $1: 3,
  below: 0. A prize that dwarfs the audience is bait until
  proven otherwise.
- **Entry cost (25):** tasks <= 3: 8, <= 6: 5, <= 10: 2;
  minutes <= 5: 7, <= 15: 4, <= 30: 2; no KYC: 5; no wallet
  connect: 5.
- **Transparency (20):** winner selection stated 8, payout
  method known 7, deadline >= 48h: 5, >= 12h: 3, > 0h: 1.

## Hard blockers (verdict SKIP, score capped at 20)

1. Seed phrase or private key requested.
2. Deposit required to enter or to claim.
3. Signing required just to enter.
4. Unverifiable source: unverified account AND no
   official-channel announcement.
5. Deadline already passed.
6. Entry fee at least the prize per winner.

## Verdicts

- **ENTER** (score >= 75, no blocker): do the free tasks;
  watch the official channel for the winner announcement.
- **ENTER WITH CARE** (score >= 45, no blocker): burner/empty
  wallet if a connect is required; compare expected value per
  hour with your other free tasks first.
- **SKIP** (score < 45 or any blocker): do not enter, connect,
  sign, or deposit.

Expected value = `prize_usd / entrants_estimate -
entry_fee_usd`; per hour divides by `entry_minutes / 60`.
It is a rough average, not a promise: most entrants win
nothing.
