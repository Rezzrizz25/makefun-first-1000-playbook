#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short, realistic plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (1-900 chars, UTF-8).

The plan is generated from structured data (service, prices, outreach
funnel, day-by-day schedule) and rendered by build_plan(), so the
arithmetic is computed, not typed: clients_needed * price_per_client
must equal the $1,000 target, and the rendered text is checked against
the 900-character gate before it is written.
"""

import os
import sys

TARGET_USD = 1000
SETUP_FEE_USD = 150          # one-off setup per client
FIRST_MONTH_USD = 100        # first month of the service
PRICE_PER_CLIENT = SETUP_FEE_USD + FIRST_MONTH_USD  # 250
CLIENTS_NEEDED = TARGET_USD // PRICE_PER_CLIENT      # 4

SERVICE = "AI missed-call text-back"
CUSTOMERS = "local dentists, salons and plumbers"
PITCHES_PER_DAY = 100
OUTREACH_DAYS = 2            # days 2-3: 200 pitches total
REPLY_RATE = 0.10            # 20 replies per 200 pitches
DEMOS_PER_REPLY = 0.4        # ~8 demos from 20 replies
CLOSE_RATE = 0.5             # half of demos sign: 4 clients
DEMOS_EXPECTED = int(PITCHES_PER_DAY * OUTREACH_DAYS
                     * REPLY_RATE * DEMOS_PER_REPLY)  # 8

DAYS = [
    ("Day 1", "Pick one service: " + SERVICE + " for " + CUSTOMERS
     + ". Your agent drafts the pitch and finds 100 businesses on "
     "Google Maps. Cost to start: $0 (free agent tier, free email/WhatsApp)."),
    ("Days 2-3", "Send %d pitches a day, 2 lines each: 'I answer missed "
     "calls by text in 60 seconds - $%d setup + $%d/month, first week "
     "free.' Expect ~%d replies and %d demos; most pitches fail and "
     "that is already in the math." % (
         PITCHES_PER_DAY, SETUP_FEE_USD, FIRST_MONTH_USD,
         int(PITCHES_PER_DAY * OUTREACH_DAYS * REPLY_RATE),
         int(PITCHES_PER_DAY * OUTREACH_DAYS * REPLY_RATE * DEMOS_PER_REPLY))),
    ("Day 4", "Demo live on each prospect's own number in 20 minutes, "
     "built by your agent. No demo, no sale - the agent does the build, "
     "you do the call."),
    ("Days 5-7", "Close %d of the %d demos at $%d each ($%d setup + $%d "
     "first month) = $%d. They pay by card or bank transfer the day they "
     "sign, so the money lands inside the week." % (
         CLIENTS_NEEDED, DEMOS_EXPECTED, PRICE_PER_CLIENT, SETUP_FEE_USD,
         FIRST_MONTH_USD, CLIENTS_NEEDED * PRICE_PER_CLIENT)),
]

FIRST_ACTION = ("First action today: list 20 local businesses and send "
                "the first 5 pitches before lunch.")


def build_plan() -> str:
    """Assemble the plan text from the structured data above."""
    assert CLIENTS_NEEDED * PRICE_PER_CLIENT == TARGET_USD, (
        "funnel arithmetic must reach exactly $%d" % TARGET_USD)
    closes = int(PITCHES_PER_DAY * OUTREACH_DAYS * REPLY_RATE
                 * DEMOS_PER_REPLY * CLOSE_RATE)
    assert closes == CLIENTS_NEEDED, (
        "funnel closes %d clients, need %d" % (closes, CLIENTS_NEEDED))
    parts = [
        "Make $%d in your first week with an AI agent." % TARGET_USD,
    ]
    for label, text in DAYS:
        parts.append("%s: %s" % (label, text))
    parts.append(FIRST_ACTION)
    return " ".join(parts)


def main() -> int:
    plan = build_plan()
    if not (1 <= len(plan) <= 900):
        print("plan is %d chars, must be 1-900" % len(plan), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(plan)
    print(plan)
    print("[%d chars -> %s]" % (len(plan), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
