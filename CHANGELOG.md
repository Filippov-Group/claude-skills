# Changelog

## erp-crm-lead-finder 1.2.0 (2026-12-04)

Search fix after a real run for companies of 5 to 50 staff returned zero verified leads: it searched job boards and tenders only, the boards blocked it, and the three RFPs it found were closed.

- Step 2 now plans the hunt by company size first (new playbook section 1). Small buyers show their need in owner forums, reviews of the tools they outgrow and admin or operations job posts, not in tenders or "ERP manager" titles.
- Source order and fallbacks (playbook section 2): open sources first, job boards and professional networks last. A blocked source goes to the manual queue and the hunt moves on; it never ends because one site blocked. Every bucket is tried in at least two source types before stopping.
- Size evidence (playbook section 6): where to look when headcount is not published. Unknown size no longer drops a lead with a strong signal; a size clearly outside the band does.
- Noise filters run before anything enters any file, including the manual queue and the watch list. New filters: a system the user does not work with and no sign of leaving it, and buyers outside the size band.
- Coordinator for the lead-finding suite: when source skills that share the new candidates format are installed (forum, switching, job post, tender and company event signals), the skill merges their files and verifies every candidate itself.
- Zero-lead runs now report which buckets and source types were covered and the one change most likely to help.
- Account check before outreach: the company's current tools, the agency credited for its site, and the ties it names publicly (parent company, owners or investors, franchise, partners, key clients, suppliers or buying group, advisers, associations and awards), noted in `caution`; legal or financial red flags stay out of outreach; plus intro paths from the user's own relationships when `ICP_MODEL.md` lists them (new optional template section). With the suite's lead-account-research skill installed, its suggested angle and people file feed the opener and channel; with lead-report-pack installed, the run's files become a client-ready pack.
- Candidates format: relative ages become approximate dates marked in `doubts`; the same username on two sites may be merged as probably the same poster, never used to identify them.
- Written by hand from the real run and not benchmarked: the benchmark has no web access, so it cannot test searching.

## erp-crm-lead-finder 1.1.0 (2026-12-01)

- Universal: no default market, size or language. When no ICP_MODEL.md or message covers them, the skill asks once, in up to five numbered questions, then offers to save the answers.
- Scope widened from ERP and CRM implementation to workflow automation (n8n, Make, Zapier), with new CRM and automation search phrasing in English, French and Russian, and guidance for any other language and market.
- Agencies, consultancies and staffing firms count as buyers when the signal concerns their own operations. Only competitors, recruiters posting for unnamed clients and software vendors are excluded.
- Credits: added coldoutboundskills (GrowthEngineX, MIT) as a fourth source, and listed b2b-lead-hunter-skill (no license) and erpnext-skill under "Reviewed, not used". A word-for-word check against all six sources found no copied passages beyond formula and HTML boilerplate.
- Report: Filippov Group palette (monochrome, Inter, 14px corners) in light and dark mode.

## Repository (2026-12-01)

- STYLE.md: skills are universal and ask for specifics; the internal market profile sets priorities and test scenarios only. Added the brand palette, the FG-POL-001 evidence rule and the "Reviewed, not used" credits rule.
- Validator: a skill's instructions may not name the company.

## erp-crm-lead-finder 1.0.0 (2026-12-01)

- First release under Filippov Group LLC.
- Added an MIT license and the full license notices for the three source skills.
- Report script: watch-list links must be http(s). The script refuses other schemes and never renders them as links.
- Outreach rules: added a legal check by recipient country (CASL, GDPR, ePrivacy and PECR, 38-FZ and 152-FZ, CAN-SPAM).
- Report footer now names the skill and Filippov Group.
