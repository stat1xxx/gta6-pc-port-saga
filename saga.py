#!/usr/bin/env python3
"""Print the GTA 6 PC port saga as a git-log-style feed. Made for screen recording.

Usage: python3 saga.py [--fast]
"""
import hashlib
import sys
import time

Y, G, R, C, D, B, X = "\033[33m", "\033[32m", "\033[31m", "\033[36m", "\033[2m", "\033[1m", "\033[0m"

EVENTS = [
    ("2026-10-31", "claude",   Y, "Reports: Claude refuses game cloning and reverse-engineering"),
    ("2026-11-19", "launch",   G, "GTA 6 ships on PS5 + Xbox Series X|S. Leaked Xbox build appears, no exe"),
    ("2026-11-20", "dlss5",    C, "PS5 stream re-rendered on RTX 5090 with DLSS 5. Not native"),
    ("2026-11-23", "leak",     Y, "Main executable of the Xbox build released"),
    ("2026-11-24", "dmca",     R, "Take-Two DMCA vs Leonida. GitHub disables 3,007 repos"),
    ("2026-11-27", "mac",      C, "GTA 6 boots on Apple Silicon. Best builds: ~3-5 FPS"),
    ("2026-11-xx", "claude",   Y, "Foxhound dev burns employer's weekly Claude limit, access cut"),
    ("2026-12-01", "dmca",     R, "VIctory + forks wiped. Total ~7,855 repos"),
    ("2026-12-01", "dmca",     D, "Filings mention Take-Two's 'commercial release'"),
    ("2026-12-03", "claude",   R, "Leonida Legacy shuts down. Founder claims $600K+ liability (arrest unconfirmed)"),
    ("2026-12-xx", "local",    G, "Port devs move to local models on their own hardware"),
    ("2026-12-15", "status",   C, "Official PC date: none announced. Mac: never announced"),
]


def main() -> None:
    delay = 0.05 if "--fast" in sys.argv else 0.6
    print(f"{B}$ git log --oneline gta6-pc-port-saga{X}\n")
    for date, tag, color, msg in reversed(EVENTS):
        sha = hashlib.sha1(msg.encode()).hexdigest()[:7]
        print(f"{Y}{sha}{X} {D}{date}{X} {color}[{tag}]{X} {msg}")
        time.sleep(delay)
    print(f"\n{D}sources: SOURCES.md{X}")


if __name__ == "__main__":
    main()
