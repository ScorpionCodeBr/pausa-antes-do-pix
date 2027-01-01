# Roadmap — Pausa Antes do Pix

Honest ruler ("só nós e código"): the denominator counts only what this
project controls — design, training content, the local checker, the action
card, tests and the site. It does NOT count adoption, bank behaviour,
platform changes or scam rates, which no code here can move.

## Sub-milestones

| # | Sub-milestone | Status |
|---|---|---|
| A1 | Problem evidence base (FBSP/Datafolha, Febraban, BCB statistics, each with source + date) | done |
| A2 | Design note in PT/EN/ES (tools, scoring table, MED card, honest limits) | done |
| B1 | Branching scam simulator engine (static, in-browser) | done |
| B2 | Five training scenarios in PT/EN/ES (fake security desk, new-number relative, swapped bill, fake rental, relative in trouble), all fictional and labelled | done |
| C1 | Message risk checker — Python reference implementation with documented patterns/weights | done |
| C2 | Message risk checker — JavaScript mirror running 100% on-device, with the on-page privacy statement | done |
| C3 | Checker test suite: scam fixtures flagged, legitimate fixtures not high-risk, band/verdict honesty | done |
| D1 | MED action card in PT/EN/ES, verified against BCB sources (80-day window, 7-day analysis, MED 2.0) | done |
| E1 | Trilingual site generated from sources, elderly-first (large type, big buttons, plain language) | done |
| E2 | CI: tests + CLI smoke + site rebuild determinism check | done |
| F1 | Audio narration of the scenarios and the MED card — on-device narration (Web Speech API, the voice already on the visitor's device; nothing recorded, sent or downloaded), big listen/stop buttons in PT/EN/ES, slightly slower rate; `assets/narration.js` + simulator/MED wiring in `tools/build_site.py` | done |
| F2 | Printable fridge-door MED card (PDF) — one A4 page per language, large type, hand fill-in fields (bank, card phone, protocol); pure-stdlib generator `tools/build_med_card.py`, facts re-verified against BCB sources on 2026-12-31 | done |

## Current count

**12/12 sub-milestones = 100% of v1.0.** All named sub-milestones are done;
version is 1.0.0. Further rounds are maintenance only.
