# GTA 6 PC Port Saga — Tracker

A sourced timeline of the unofficial GTA 6 PC port race: leaked builds, AI-written recompilers, Claude usage blowups, and Take-Two's GitHub takedowns.

Companion repo for this post by [@0x_stat1x](https://x.com/0x_stat1x/status/2132185048245817586).

> **Status (Dec 15, 2026):** Rockstar has not announced or dated a PC version. Everything below about arrests and damages is *reported* or *claimed*, not confirmed by police or courts.

---

## TL;DR

| What | Number | Status |
|---|---|---|
| Console launch | Nov 19, 2026 (PS5, Xbox Series X\|S) | Confirmed |
| First DMCA wave (Leonida network) | 3,007 repos | Confirmed by GitHub |
| Later DMCA waves | ~7,855 repos | Reported |
| Damages claimed against Leonida Legacy founder | $600,000+ | Claimed by the dev himself |
| Arrest of Leonida Legacy founder | — | Claimed by project admins, unconfirmed |
| Official PC release date | — | Not announced |

---

## Timeline

| Date (2026) | Event |
|---|---|
| **Nov 6, 2025** | Rockstar sets Nov 19, 2026 as the console date (second delay). |
| **Nov 19** | GTA 6 launches on PS5 and Xbox Series X\|S. A leaked Xbox build appears the same day, without its executable. |
| **Nov 19–20** | Modders show GTA 6 "on PC" with DLSS 5. Not native: a PS5 renders the game, and an RTX 5080/5090 re-renders the captured video stream. |
| **Nov 23** | Leaker Cyberleek releases the build's main executable (after a meme-coin stunt that missed its target). |
| **Nov 24–25** | Take-Two files a DMCA against **Leonida**, a "native PC recompilation of the Xbox version." GitHub disables the whole network: **3,007 repos**. |
| **Late Nov** | **Foxhound** (a fork of VIctory) dev loses access to his employer's Claude Code after burning the company's full weekly limit. |
| **Dec 1** | Second wave: **VIctory** and thousands of forks go down. Reported total climbs to **~7,855 repos**. Filings reference work done ahead of Take-Two's "commercial release." |
| **Dec 3** | **Leonida Legacy** (a separate project) shuts down. Founder *Orkan* says he used a Claude Opus 5.5 exploit for near-unlimited tokens (since patched) and that a company holds him liable for **$600,000+**. Admins claim he was arrested; this is not independently confirmed. |
| **Dec 13** | Still no PC date from Rockstar. |

---

## The AI side

| When | Event |
|---|---|
| **Late Oct 2026** | Users report Claude refusing to help with game cloning, decompiling and reverse-engineering. No official statement from Anthropic at first. |
| **Dec 2026** | Port devs reportedly move to local models on their own hardware, out of reach of both GitHub takedowns and cloud AI restrictions. |
| **Sep 2026** | Precedent: a developer used GPT-6 Astra to fix Age of Empires IV on Apple Silicon, going from ~8 FPS to 70–150 FPS. |
| **Dec 2026** | OpenAI ships GPT-6.3 Astra, which tops code-migration benchmarks. No confirmed GTA 6 work with it yet. |

---

## GTA 6 on Mac

| Build | Approach | Reported status |
|---|---|---|
| VIctory for macOS / Halfwave | Translation layers (Rosetta 2, CrossOver, D3DMetal) | Loads into the world, ~3–5 FPS on M4 Pro, ~2 FPS while driving a boat |
| JB's build | Native ARM64 + Metal decompilation of the Xbox build | Boots to loading screens on a base M5. No gameplay shown |

**Bottom line:** GTA 6 runs on Apple Silicon, but nobody has shown it playable yet. The gap between ~5 FPS and playable is exactly the kind of code-migration work models like Astra are being pointed at.

---

## Projects mentioned

| Project | What it was | Fate |
|---|---|---|
| Leonida | Native PC recompilation of the leaked Xbox build | DMCA'd with 3,007 repos |
| VIctory | One of the first to boot the Xbox build on Windows | DMCA'd Dec 1 |
| Foxhound | Fork of VIctory | Paused after the dev's Claude access was cut; reported as still live after Dec 1 |
| Leonida Legacy | Separate port, run by Orkan | Shut down Dec 3 |

**Note:** Leonida and Leonida Legacy are different projects. They get mixed up a lot.

---

## Why this matters

1. **AI changed the cost of porting.** A console-to-PC recompiler used to take a team years. Now solo devs try it with coding agents, and the bottleneck is token budgets, not skill.
2. **The bill is real.** One dev burned through a company's weekly Claude limit. Another faces a claimed $600K+ liability.
3. **Publishers respond at scale.** Thousands of repos come down at once because forks are treated as infringing "to the same extent" as the original.

---

## Sources

See [`SOURCES.md`](SOURCES.md).

## Disclaimer

This repository contains **no game files, no code from any port, and no links to leaked builds.** It is a news timeline. Requests to add download links will be closed.

## License

Text: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit @0x_stat1x.
