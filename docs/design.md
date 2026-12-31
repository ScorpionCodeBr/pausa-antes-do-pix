# Pausa Antes do Pix — Design, Evidence and Limits

## 1. The problem, with numbers and sources

Financial scams became a mass experience in Brazil:

- **24 million victims** of financial scams in 12 months (Jul/2024–Jun/2025), with estimated losses of **~R$ 29 billion** — Brazilian Forum on Public Safety (FBSP) and Datafolha, survey published in 2025.
- **44% of elderly people** have already faced at least one scam attempt — Febraban survey, published in 2025.
- Of the money confirmed as Pix fraud in 2025, the Special Return Mechanism (MED) returned only **R$ 696 million of R$ 7.77 billion** — Central Bank of Brazil statistics, compiled in 2026 from the official 2025 data. In other words: **recovery is the exception; not falling for it is the rule** — which is why this project is about prevention and first response, not recovery.

The most common scams are not technically sophisticated: they are theatre. A call from the "security desk", a relative on a new number, a swapped bill, a too-cheap rental, a "relative in trouble". All use the same ingredients: **hurry, secrecy, fear and a request for payment or for a code**. Whoever recognises the ingredients recognises the scam — and recognising can be trained.

## 2. What the project builds

### 2.1. Scam simulator (safe training)

Branching stories, **100% fictional and labelled as training**, running in the browser: the fake bank security desk, the relative on a new number, the swapped bill, the fake rental and the relative in trouble (virtual kidnapping). The person makes choices, errs at no cost and reads, at each step, **which red flag was in that message**. Characters, names, numbers and amounts are invented for training.

### 2.2. Message checker — 100% local

The person pastes a suspicious message and receives a score of **signs of a scam**, with each sign explained in plain language. The checker runs **entirely on the device** (JavaScript on this page, no server): **nothing pasted ever leaves the device** — no account, no upload, no record. The Python reference implementation, covered by tests, documents the same patterns.

**The checker points out signs; it issues no verdict.** A high score means "stop and check through an official channel". A low score does **not** mean "it is safe": it only means the known signs did not appear.

### 2.3. MED action card

If the scam already happened, the first minutes are worth more than the next 80 days. The card summarises, in plain language: dispute **immediately** in your own bank's app and ask for the **MED** (Special Return Mechanism, Pix Regulation, BCB Resolution No. 1/2020); the request may be made within **up to 80 days** of the Pix date, but the chance of blocking depends on the first hours; the institutions' analysis takes up to 7 days and, with blocked balance and confirmed fraud, the return happens within 11 days of the dispute; since Feb/2026, MED 2.0 (BCB Resolution No. 493/2025) also tracks the money into the following accounts. Save the evidence (chat screenshots, the number, the receipt, the protocol) and, if the bank denies or does not answer, complain to its ombudsman and then to the Central Bank. **MED does not guarantee a return**: it depends on balance existing in the tracked accounts.

## 3. The signs and their weights (checker)

| Sign | Weight | Why |
|---|---|---|
| Request to move money to a "safe account" / "security Pix" | 30 | A bank never asks that |
| "Relative" on a new number asking for money | 25 | The most common WhatsApp scam |
| Request for a code/SMS/token | 25 | The code is the password of the moment |
| Fake authority (security desk, central bank) | 20 | Central banks do not call customers |
| Manufactured urgency ("now", "do not hang up") | 20 | Scams need hurry |
| Request for secrecy | 18 | Secrecy blocks checking |
| Threat of blocking/loss | 15 | A threat is pressure, not procedure |
| Prize with a release fee | 15 | A real prize never charges |
| Deposit before visiting a property | 15 | Signature of the fake rental |
| Link, especially shortened | 12 | Banks do not fix accounts by link |

Bands: **0–24** few signs · **25–54** attention · **55–100** many signs of a scam. The score sums the weights of the signs present and is capped at 100.

## 4. Accessibility as a requirement, not decoration

Large type, short sentences, big buttons, strong contrast, no unexplained jargon. The audience that suffers the most scam attempts tolerates complicated interfaces the least: **if grandma cannot use it, the project failed** — even with the right code.

## 5. Honest limits

- **It does not recover money.** A Pix authorised by the victim is the hardest MED case; this project promises a return to no one.
- **It does not talk to banks.** There is no integration with any institution; the dispute is made by the person, in their own bank's app.
- **It does not replace MED or the police.** The action card guides the first steps; a police report and the official channels remain the formal paths.
- **The checker errs both ways.** A message without the known signs may be a new scam; a message with signs may be legitimate and badly written. That is why it speaks of **signs**, never of verdicts.
- **Education has a ceiling.** Training lowers the chance of falling; it does not zero it. A complete defence would require changes by banks and platforms beyond this project's reach — and the text says so instead of pretending otherwise.

## 6. Sources

- FBSP/Datafolha (2025): 24 million victims in 12 months, ~R$ 29 billion in losses.
- Febraban (2025): 44% of elderly people have already faced a scam attempt.
- Central Bank of Brazil: 2025 Pix/MED statistics (R$ 696 million returned of R$ 7.77 billion in confirmed fraud), compiled in 2026.
- BCB Resolution No. 1/2020 (Pix Regulation, MED, art. 41-B): dispute within up to 80 days of the transaction.
- BCB Resolution No. 493/2025 (MED 2.0): tracking beyond the first receiving account, mandatory since 2 February 2026.

---

# Part II — Manifesto

The full manifesto is in `MANIFESTO.md`, at the repository root, and at the end of this page.
