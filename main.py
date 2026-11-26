#!/usr/bin/env python3
"""rejected-olympic-sports: one funny single-line sport the Olympics turned down.

Entry for make.fun's "Rejected Olympic Sports" bounty: a made-up event, real
enough to sound like a broadcast, absurd enough to be funny, at most 200 chars.
"""

LINE = "Synchronised Queueing: four athletes, one post office, zero urgency. Judged on patience, passive aggression, and who sighs the loudest."

MAX_CHARS = 200


def event():
    """Return the rejected sport, guaranteed inside the bounty's 200-char cap."""
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    return LINE


def main():
    print(event())


if __name__ == "__main__":
    main()
