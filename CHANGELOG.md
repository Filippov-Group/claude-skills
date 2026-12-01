# Changelog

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
