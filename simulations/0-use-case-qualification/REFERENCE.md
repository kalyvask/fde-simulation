# Reference Answer

> **Spoiler.** Read only after you have scored the candidates and written your charter. This is one defensible answer, not the only one. Your charter can differ and still score 3s if the reasoning holds.

## Calder

| Gate | C1 Chatbot | C2 FNOL triage | C3 SIU scoring |
|---|---|---|---|
| Pain | 1 | 2 | 1 |
| Baseline | 1 | 2 | **0** |
| Data access | **0** (10-14 week gateway queue) | 2 | **0** (PHI not approved) |
| Owner | **0** | 2 | 1 |
| Reversibility | **0** (claimant-facing statements are exam evidence) | 2 (auto-pay within existing BPO L1 authority; human route otherwise) | **0** (wrong referral delays an injured claimant) |
| Repeatability | 2 | 2 | 1 |
| Path to production | 1 | 2 (BPO renewal in ~12 months) | 1 |

**Pick: C2.** It is the only candidate with no zeros, and it maps to a decision the board already cares about: whether to renew a BPO contract.

**How to decline C1 to Maria:** "The chatbot speaks for Calder to claimants in 14 states, and every sentence it says is evidence in your next market-conduct exam. With two findings already, that is the wrong first bet. If FNOL triage works, first-touch time drops and the status calls drop with it. Then we revisit the chatbot with a named owner and the gateway work done."

**Why C3 waits:** no measured leakage baseline, PHI not cleared, and only 300 labels. Verisk already scores fraud. Revisit once the CISO approves PHI handling and Finance measures leakage.

**Sample charter metrics:** baseline median FNOL-to-first-touch is 4.2 hours and BPO L1 costs $42 per claim, both from Tom Reilly's weekly report. Success means 80% straight-through on the in-scope slice, with the QA re-open rate no worse than today. The pilot is killed if any auto-pay exceeds delegated authority or the re-open rate rises for two consecutive weeks; Tom calls it.

## Helix

| Gate | H1 Trade ideas | H2 Note drafter | H3 Alt data |
|---|---|---|---|
| Pain | 1 | 2 | 1 |
| Baseline | **0** | 2 | **0** |
| Data access | 2 | 2 | **0** (terms of service, 9-week procurement) |
| Owner | **0** (disputed) | 2 | 1 |
| Reversibility | **0** (sizing from research to trading crosses the Chinese wall) | 2 (analyst reviews and owns every note) | 1 |
| Repeatability | 1 | 2 | 2 |
| Path to production | 1 | 2 (retention plus the trading window) | 1 |

**Pick: H2.**

**How to decline H1 to Sarah:** "The problem isn't compliance reviewing the ideas. A research system that sends sizing to the desk is the Chinese-wall breach, reviewed or not. Your three-year clean record is worth more than one season of ideas. The note drafter gets research to the trading window faster without crossing that line. That's your alpha-decay fix, and it's the one Mei can sign."

**Sample charter metrics:** the baseline is 4 hours per note and a median 4-hour publication latency, measured by David's process audit. Success means a 30-minute median review time on real notes for 2 analysts over one earnings cycle, with zero uncited numbers in published notes. The pilot is killed by any MNPI reaching an LLM context, or by Rachel Kim's veto on quality; Mei and Rachel call it.

## Common mistakes

- Picking the favourite because the exec has budget authority. Authority is not ownership.
- Scoring Reversibility on the model's accuracy instead of on what happens when it is wrong.
- Charters whose success metric has no current value. If you can't write the number down today, it isn't a baseline.
