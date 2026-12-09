#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short, numbered plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (or to the path given as the
first argument, or in the ENTRY_OUTPUT environment variable, for
local testing). Pure Python standard library, deterministic: the
same bytes come out on every run.

SPDX-License-Identifier: MIT
"""

import hashlib
import os
import sys

# The entry: one short plan, at most 900 characters. Plain ASCII,
# numbered steps, concrete numbers throughout.
ENTRY = (
    "Sell a $250 AI missed-call text-back to small businesses: "
    "plumbers, dentists, salons that miss calls.\n"
    "\n"
    "1. Day 1: the agent finds 200 local firms on Google Maps with "
    "reviews saying 'never answers'. Cost to start: $0 - "
    "free agent tier, Gmail, Stripe link.\n"
    "\n"
    "2. Days 1-3: the agent drafts 40 personal emails a day "
    "('3 reviews say you miss calls - here is a 60-second demo of an "
    "AI texting callers back'). You send them. "
    "Expect 8 replies, 5 calls.\n"
    "\n"
    "3. Days 2-5: the agent builds each live demo in 20 minutes while "
    "you are on the call. $250: $125 upfront, $125 on go-live. "
    "Close 5, expect 1 to bail.\n"
    "\n"
    "4. Days 4-7: the agent connects each demo to the client's real "
    "number (Twilio ~$15/client, paid from the deposit) "
    "and hands it over.\n"
    "\n"
    "Math: 4 clients x $250 = $1,000. Stripe takes ~3% "
    "(~$30); if the 5th close lands, it covers that. "
    "Start today: ask the agent for the first 40 businesses "
    "in your town."
)

MAX_CHARS = 900


def output_path() -> str:
    """Where to write the entry: CLI arg, then env var, then default."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    chars = len(text)
    if not 1 <= chars <= MAX_CHARS:
        print(f"entry is {chars} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path}: {chars} chars, {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
