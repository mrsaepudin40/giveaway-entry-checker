#!/usr/bin/env python3
"""Score a crypto giveaway / raffle before entering it.

Reads one JSON snapshot (see reference/giveaway-rules.md) and
prints a JSON report: score 0-100, verdict ENTER / ENTER WITH
CARE / SKIP, hard blockers, prize per winner, and expected
value when an entrant estimate is supplied.

Standard library only. No network, no API key.
"""

import json
import sys

REQUIRED = [
    "giveaway_name", "organizer", "official_account_verified",
    "announced_on_official_channel", "past_payouts_verified",
    "prize_usd", "winners_count", "organizer_followers",
    "entry_fee_usd", "requires_deposit", "requires_seed_phrase",
    "requires_kyc", "requires_wallet_connect", "requires_signing",
    "entry_tasks_count", "entry_minutes", "deadline_hours_left",
    "winner_selection_transparent", "payout_method_known",
]


def band(value, bands):
    """bands: list of (upper_bound_inclusive, points), ascending."""
    for bound, points in bands:
        if value <= bound:
            return points
    return bands[-1][1]


def check(snap):
    missing = [k for k in REQUIRED if k not in snap]
    if missing:
        raise ValueError(f"missing fields: {', '.join(missing)}")

    prize = float(snap["prize_usd"])
    winners = int(snap["winners_count"])
    followers = int(snap["organizer_followers"])
    fee = float(snap["entry_fee_usd"])
    if winners < 1:
        raise ValueError("winners_count must be >= 1")
    if prize < 0 or fee < 0 or followers < 0:
        raise ValueError("prize_usd, entry_fee_usd, organizer_followers must be >= 0")

    prize_per_winner = prize / winners
    prize_per_follower = prize / followers if followers else float("inf")

    blockers = []
    if snap["requires_seed_phrase"]:
        blockers.append("asks for a seed phrase or private key to enter")
    if snap["requires_deposit"]:
        blockers.append("requires a deposit to enter or to claim")
    if snap["requires_signing"]:
        blockers.append("requires signing a transaction/message just to enter")
    if not snap["official_account_verified"] and not snap["announced_on_official_channel"]:
        blockers.append("source is unverifiable: account not verified and not announced on an official channel")
    if float(snap["deadline_hours_left"]) <= 0:
        blockers.append("deadline has already passed")
    if fee > 0 and fee >= prize_per_winner:
        blockers.append("entry fee is at least the prize per winner")

    # Source legitimacy (30)
    source = 0
    source += 12 if snap["official_account_verified"] else 0
    source += 10 if snap["announced_on_official_channel"] else 0
    source += 8 if snap["past_payouts_verified"] else 0

    # Prize realism (25): a huge prize from a tiny account is bait.
    realism = band(prize_per_follower, [(0.01, 15), (0.05, 12), (0.25, 8), (1.0, 4), (float("inf"), 0)])
    realism += band(-prize_per_winner, [(-100, 10), (-25, 8), (-10, 6), (-1, 3), (0, 0)])

    # Entry cost (25)
    cost = band(int(snap["entry_tasks_count"]), [(3, 8), (6, 5), (10, 2), (10**9, 0)])
    cost += band(float(snap["entry_minutes"]), [(5, 7), (15, 4), (30, 2), (float("inf"), 0)])
    cost += 0 if snap["requires_kyc"] else 5
    cost += 0 if snap["requires_wallet_connect"] else 5

    # Transparency (20)
    transparency = 8 if snap["winner_selection_transparent"] else 0
    transparency += 7 if snap["payout_method_known"] else 0
    hours = float(snap["deadline_hours_left"])
    transparency += 5 if hours >= 48 else 3 if hours >= 12 else 1 if hours > 0 else 0

    score = source + realism + cost + transparency
    if blockers:
        score = min(score, 20)

    if blockers or score < 45:
        verdict = "SKIP"
    elif score >= 75:
        verdict = "ENTER"
    else:
        verdict = "ENTER WITH CARE"

    entrants = snap.get("entrants_estimate")
    ev = None
    ev_per_hour = None
    if entrants:
        ev = round(prize / int(entrants) - fee, 4)
        minutes = float(snap["entry_minutes"])
        if minutes > 0:
            ev_per_hour = round(ev / (minutes / 60), 2)

    notes = []
    if snap["requires_kyc"]:
        notes.append("KYC required: only worth it for a large, verified prize")
    if snap["requires_wallet_connect"] and not snap["requires_signing"]:
        notes.append("wallet connect without signing: use a burner/empty wallet")
    if prize_per_follower > 0.25:
        notes.append("prize is large relative to organizer audience: classic bait shape")
    if not snap["winner_selection_transparent"]:
        notes.append("winner selection method not stated: winners may never be announced")

    return {
        "giveaway_name": snap["giveaway_name"],
        "organizer": snap["organizer"],
        "score": score,
        "verdict": verdict,
        "hard_blockers": blockers,
        "components": {
            "source_legitimacy": source,
            "prize_realism": realism,
            "entry_cost": cost,
            "transparency": transparency,
        },
        "prize_per_winner_usd": round(prize_per_winner, 2),
        "prize_per_follower_usd": round(prize_per_follower, 4) if followers else None,
        "expected_value_usd": ev,
        "expected_value_per_hour_usd": ev_per_hour,
        "notes": notes,
    }


def main(argv):
    if len(argv) != 2:
        print("usage: python3 scripts/check.py <snapshot.json>", file=sys.stderr)
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        snap = json.load(fh)
    try:
        report = check(snap)
    except (ValueError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
