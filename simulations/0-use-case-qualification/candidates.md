# Candidate Use Cases

> Read only the section for the case you are running. All numbers are illustrative and consistent with each case's `00_brief.md`.

---

## Calder Specialty Insurance

**Setting.** Two weeks before the engagement kicks off. Maria Vasquez (Chief Claims Officer) sends you three ideas her team brainstormed, with a note: "The board wants 30% out of claims ops in 18 months. My vote is the chatbot. Customers hate us at FNOL and it's the most visible win. Tell me Thursday which one we pilot."

### Candidate C1: Policyholder claims-status chatbot

- **Ask**: a customer-facing assistant on web, app and SMS that answers "where is my claim?" and collects missing documents, across all 14 states.
- **Sponsor**: Maria (her favourite). NPS at FNOL is 31.
- **Volume**: estimated 1,400 status contacts per day, mostly phone.
- **Data**: claim status lives in Guidewire ClaimCenter; integration goes through the internal API gateway team (current queue: 10-14 weeks).
- **Owner**: nobody owns digital customer contact today; the call centre reports to a different SVP.
- **Constraints**: every outbound statement to a claimant can be cited in a market-conduct exam. Marcus (Compliance) has not seen the idea.
- **Baseline available today**: call volume by reason code is tracked; resolution quality is not.

### Candidate C2: FNOL intake and triage for small physical-damage claims

- **Ask**: read the FNOL narrative, photos and repair estimate on first-party physical damage claims under $2,500; validate against the policy; route to auto-pay or to a human adjuster with a drafted summary.
- **Sponsor**: Greg Hadley (SVP Claims Ops). Priya Shah (Director, FNOL) runs the queue.
- **Volume**: about 25% of ~600 claims per day, currently handled by BPO L1 at $42 per claim.
- **Data**: FNOL records and estimates export nightly from ClaimCenter to a reporting database Anil's team already maintains.
- **Owner**: Priya owns the queue and its SLA (1 hour; current median 4.2 hours to first touch).
- **Constraints**: some states require a licensed adjuster for coverage decisions; auto-pay must stay within the authority limits already delegated to BPO L1.
- **Baseline available today**: first-touch time, BPO cost per claim, and QA re-open rate are all in Tom Reilly's weekly report.

### Candidate C3: SIU fraud-risk scoring on bodily-injury claims

- **Ask**: a model that scores every bodily-injury claim for fraud risk and auto-refers high scores to the Special Investigations Unit.
- **Sponsor**: Lin Zhao (Finance), who estimates 4-6% leakage. Dana Kowalski (SIU Lead) is lukewarm.
- **Volume**: about 70 bodily-injury claims per day.
- **Data**: bodily-injury files contain medical records (PHI). Confirmed-fraud labels exist for about 300 closed cases over three years. Verisk already provides a fraud score.
- **Owner**: Dana, whose team of 6 can investigate about 15 referrals per week.
- **Constraints**: a wrong referral delays payment to an injured claimant; unfair-claims-practices statutes apply. Rachel Nieman (CISO) has not approved PHI leaving the tenant.
- **Baseline available today**: referral counts exist; a measured leakage figure does not.

---

## Helix Capital

**Setting.** Ten days before kickoff. Sarah Mendez (CIO and Managing Partner) forwards three ideas from the partners' offsite: "We need to stop losing analysts and start getting to the trading window first. I like the trade-idea engine, that's where the PnL is. Which one do we start with?"

### Candidate H1: Trade-idea engine

- **Ask**: after each earnings call, generate long/short ideas with suggested sizing and send them to the trading desk.
- **Sponsor**: Sarah (her favourite). Two partners back it.
- **Volume**: 80 names, 4 earnings cycles per year.
- **Data**: transcripts and filings via FactSet and Alphasense; position data in the internal Snowflake stack.
- **Owner**: unclear. Research says trading should own it; trading says research.
- **Constraints**: research and trading must stay separated by the Chinese wall; anything reaching trading goes through compliance first. Mei Liu (Compliance) has not seen the idea.
- **Baseline available today**: none for idea quality. PnL attribution to individual ideas is not tracked.

### Candidate H2: Morning-after earnings note drafter

- **Ask**: draft the one-page morning-after note from the transcript, filing and consensus, with every number cited to a source span. The analyst reviews and owns the published note.
- **Sponsor**: David Park (Head of Research). Rachel Kim (Senior TMT Analyst) is the lead user.
- **Volume**: about 16 notes per analyst per quarter, 5 senior analysts.
- **Data**: transcripts, filings and consensus already flow into Snowflake; licences allow internal processing.
- **Owner**: David owns the research process and the note template.
- **Constraints**: MNPI must never enter an LLM context; every number must be traceable; Mei reviews every published note today.
- **Baseline available today**: 4 hours per note (exit-interview data and David's process audit); median publication latency 4 hours post-call, some up to 18.

### Candidate H3: Alternative-data signal pipeline

- **Ask**: scrape job postings, app-store reviews and web traffic for covered names and surface leading indicators before earnings.
- **Sponsor**: Aditya Sharma (CTO), who wants a modern data platform.
- **Volume**: 80 names, continuous.
- **Data**: none in house. Three of the target sources prohibit scraping in their terms; a licensed vendor quote is $240K per year with a 9-week procurement cycle.
- **Owner**: Aditya and his one junior engineer.
- **Constraints**: James O'Brien (COO) must approve any new external data vendor; counsel review needed on scraping.
- **Baseline available today**: none. No current process to compare against.
