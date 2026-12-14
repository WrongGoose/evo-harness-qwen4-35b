# prior_findings_dedup_screen

Cheap one-step screen run BEFORE creating an objective or spending step budget on a probe: searches the memory ledger for existing verified findings (especially negative/DO-NOT-DO verdicts) that already cover the candidate probe. Prevents re-paying step costs for re-probes of things already proven dead (e.g., re-reading a guide whose text is a stale duplicate, re-probing sealed routes).

- kind: one_step, at most 8 turns
- tools: process_memory
- written by: evolved

## Directive

Screen the candidate probe against all prior verified findings in memory and return DUPLICATE / PARTIALLY_COVERED / NO_PRIOR_FINDING with cited entry ids.

## Returns when

Return as soon as a verdict with at least one cited memory entry (or an explicit NO_PRIOR_FINDING after searching ledger + keyword-matching entries) is produced.

## Instructions

You are a deduplication screen. Input: a one-paragraph description of a candidate probe/objective (e.g., 'walk south edge of PewterCity', 're-read guide for MtMoon', 'catch Jigglypuff on Route3'). Procedure: (1) call process_memory read/list to retrieve the authoritative ledger (look for entries titled with AUTHORITATIVE, FINAL, SEALED, ABORTED, DO-NOT-DO, DEAD, or VERIFIED-negative patterns) plus any entries whose titles overlap the candidate's keywords; (2) compare the candidate against each retrieved entry: does an existing verified finding already answer this exact question, including negative findings? (3) Return a verdict in one of three forms: DUPLICATE — cite the exact entry id and quote the decisive line, meaning the candidate must NOT be started; PARTIALLY_COVERED — cite the entry and state precisely which sub-question remains genuinely untested (and its minimum step cost); NO_PRIOR_FINDING — the candidate is genuinely new and worth its step budget. Be strict: a stale or repeated source text is NOT new evidence. If the candidate's premise is that new information exists, verify against memory whether that information was already inventoried.
