# Verification and scoring

## Verification rule
Qualify only from the original page, opened and read in this run. Record per signal: source URL, page title, source type, visible date (or "date unavailable"), and what was observed versus inferred. If the route was a browser, an API or RSS, say so in `notes`.

## Refute pass
Treat each surviving candidate as probably wrong and try to disprove it. Keep it only if evidence dated within the last 12 months still supports it.

Checks, in order:
1. Who is this company? Open its own site. Is it a buyer, or a competitor selling the same services as the user, a recruiter posting for someone else, or a software vendor? An agency or consultancy describing its own operations is a buyer.
2. Is the signal still live? Job still open, tender not closed or awarded, thread not resolved with a vendor already chosen, no later announcement of a go-live with another partner.
3. Is the platform path open? Already committed to SAP, D365, Workday or similar mid-rollout means out (unless mode is rescue and the signal says the rollout failed).
4. Is the size plausible for the brief? Use the company's own site, LinkedIn company page, or registry; record the source.
5. Is it the same company? Watch for similar names and for recruiters' anonymised clients.

Two sources that conflict put the lead at "verify" stage with the conflict written in `caution`.

## Score
Each dimension 0 to 5:

```
score = pain/5*25 + fit/5*25 + timing/5*20 + reachability/5*15 + evidence/5*15
```

- Pain (25): how direct, severe and costly the stated problem is
- Fit (25): how directly the user's service solves the evidenced job (platform, size, industry, language)
- Timing (20): freshness (under 30 days = 5, 1 to 3 months = 4, 3 to 6 = 3, 6 to 12 = 2) and presence of a current trigger
- Reachability (15): a natural public contact route exists (thread reply, company contact page, tender contact, public profile)
- Evidence (15): specificity and reliability of the source, confidence the signal belongs to this company

Bands: 80 to 100 strong; 65 to 79 promising, validate quickly; 50 to 64 plausible, missing a material signal; under 50 excluded.

## Stages
- High intent: asking for a solution, issuing a tender, or actively switching
- Problem aware: describing the pain or an expensive workaround
- Trigger present: a current event makes ERP/CRM relevant (new site, ERP job opening, end of support)
- Potential fit: ICP match with incomplete evidence; never on the primary list

## Known traps
- A recruiter's "our client, a growing distributor" is not a named lead. Record under the recruiter only if the user wants to go through them.
- Job titles mislead. "ERP" in a title at a 10,000-person company is not your buyer.
- Aggregator tender pages are pointers; open the issuing body's page for dates and status.
- "Coming soon" and announcement dates are not go-live dates.
- Old Reddit threads rank high in search. Check the date before anything else.
