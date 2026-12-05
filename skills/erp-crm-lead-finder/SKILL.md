---
name: erp-crm-lead-finder
description: Find, verify and score companies that need ERP, CRM or workflow automation work right now (Odoo, ERPNext/Frappe, HubSpot and other CRMs, n8n, Make or Zapier automations, or a move off QuickBooks, Sage, spreadsheets, NetSuite or legacy systems), then draft source-grounded outreach and an optional one-page leave-behind per prospect. Works for any market and language, with ready search phrasing in English, French and Russian, and asks the user for anything it needs to know. Use this skill whenever the user asks to find clients, leads, prospects or buyers for ERP, CRM, Odoo, ERPNext, workflow automation, implementation, migration or integration services, asks "who needs an ERP now", wants a prospect list, a target list, buying signals, tenders or RFPs for ERP/CRM work, or wants outreach drafted for such prospects, even if they do not say "lead generation".
compatibility: Needs web search and page fetch. A browser tool (Claude in Chrome) is strongly recommended for job boards, Reddit and tender portals that block server fetches. Python 3.8+ (standard library only) for scripts/build_report.py.
license: MIT. Complete terms in LICENSE.txt
metadata:
  author: Filippov Group LLC
  version: "1.2.0"
---

# ERP/CRM Lead Finder

Turn a service description into a short list of companies that show a **current, public, verifiable** need for ERP, CRM or workflow automation work, each tied to a page the user can open, scored, and paired with a draft opener. Research only: this skill never sends messages, fills forms, applies to tenders, or creates accounts.

The list is a research hypothesis, not a customer database. Fabrication is the failure mode that kills it: one plausible lead with a dead or mismatched link costs more trust than ten missing leads. **Twelve verified leads beat thirty guessed ones.** If verification leaves fewer than asked for, ship what is verified and say exactly why.

## Reference files (read when the step says so)

- `references/signal-playbook.md`: where buyers of each company size show their need, the source order and what to do when a source blocks, the five signal buckets, query phrasings in EN, FR and RU plus how to build them for any other language, the source map by market, size evidence, and the noise filters learned in practice. Read before Step 2.
- `references/scoring-and-verification.md`: verification rules, the refute-mode check, the 0 to 100 rubric, stages. Read before Step 3.
- `references/outreach-rules.md`: opener rules, the optional one-pager, banned phrases, writing rules. Read before Step 6.
- `references/output-schema.md`: CSV columns, the candidates format that source skills share, file layout. Read before Step 2 (candidates) and Step 7.
- `assets/ICP_MODEL.template.md`: template the user can save as `ICP_MODEL.md`.

## Step 0: load context

Look for `ICP_MODEL.md` (or `ICP.md`) in the working folder or uploads, and for an existing `leads/` folder. If an ICP file exists, use it as the base. If earlier `leads/*.csv` files exist, load their company names so this run does not return duplicates.

## Step 1: write the service brief and ICP

Accept any input: a website URL, a one-line description, past client examples ("find more like X"), or a structured ICP. Fetch the URL if given. Write a brief that is specific enough to **reject** a weak match on sight:

- Service and outcome sold (e.g. "Odoo or ERPNext implementation, migration off QuickBooks/Sage, CRM setup, integrations")
- Platforms the user implements, and platforms that mean "not our deal" (a buyer mid-rollout on SAP S/4, Dynamics 365 or Workday is usually out)
- Buyer: who feels the pain (ops, finance, owner) and who signs
- Company size band, industries, geographies, and the languages buyers there use
- Engagement shapes accepted: full implementation, migration, rescue of a failed rollout, upgrade, integration, workflow automation, support
- Disqualifiers (always include: the user's competitors, meaning implementers and partners selling the same services; software vendors hiring for their own product; recruiters posting for an unnamed client; companies already listed in earlier runs). Agencies, consultancies and staffing firms are valid buyers when the signal concerns their own operations.

**Ask for what you cannot infer.** This skill serves any seller in any market, so it has no default market, company size or language. When neither an ICP file nor the user's message covers them, ask once, in a single message of short numbered questions, for the facts that change where to search:

1. What they sell, and on which platforms
2. Countries or regions, and the languages buyers there use
3. Company size band
4. Industries to favour or avoid
5. How many leads, and which mode (quick, standard, deep, tenders, rescue)

Skip anything already answered or readable from their website. If the user says "you decide" or does not know, choose a broad assumption for each gap, mark it "assumed" in the brief, and proceed. Never invent what they sell or what they charge. After the run, offer to save the answers as `ICP_MODEL.md` so the next run starts without questions.

Commit to one **primary** ICP and one **adjacent** ICP. Label anything inferred.

**Decompose compound ICPs.** "Distributors in Ontario, 20 to 100 staff, on QuickBooks, hiring ops" is four constraints and one search cannot answer it. Anchor on the most specific searchable constraint (usually the signal, not the firmographic), find companies first, then filter by the rest. Some criteria cannot be sourced publicly (e.g. "uses Sage"); record them as gaps rather than guessing (Step 7).

## Step 2: plan the hunt, then hunt signals across five buckets

Read `references/signal-playbook.md` and `references/output-schema.md`. **A hunt that ends because one site blocked finds nothing.** A run that spends itself on job boards and closed tenders returns zero leads while forums, reviews and open tenders go unread.

1. **Plan by company size.** Look up where buyers of the brief's size band show their need (playbook section 1) and put those sources first. Small companies rarely issue tenders or post "ERP manager" jobs; their owners describe the problem in forums, in reviews of the tools they outgrow, and in job posts for office, admin and operations roles.
2. **Order the sources.** Start with sources that open without signing in and rarely block: official procurement portals, public forum and community pages, review sites, the company's own careers and news pages, news search. Job boards and professional networks come last, because they often block automated reading or need a login.
3. **Use the suite's source skills when installed.** Each of these hunts one kind of signal in more depth: forum-lead-signals, switching-lead-signals, job-post-lead-signals, tender-lead-signals, company-event-lead-signals. When one is available, hand it the brief for its source and merge the candidates file it writes (format in the output schema). Otherwise work that source from the playbook yourself.
4. **Run the five buckets: explicit demand, pain, workaround, switching, timing.** When subagents exist, run one bucket per agent with the brief attached; otherwise work them in order. Each candidate comes back in the candidates format: company, source URL, source type, visible date, a one-line paraphrase, and whether the page was opened. An agent may not return a URL it did not open as opened.
5. **When a source blocks, move on.** Pace requests like a person and open pages one at a time; never bulk-fetch job boards or search pages with scripts. A site that needs a login, a CAPTCHA or accepting terms goes to `manual-queue.md` with the exact search to run; never bypass it. Then continue with the next source in the same bucket. For a job post seen on a board, look for the same posting on the company's own careers page.
6. **Cover every bucket before stopping.** Stop when you hold roughly twice the requested count in raw candidates, or when every bucket has been tried in at least two different source types. A bucket you could not cover gets one line in `journal.md` saying why. Track queries, sources and counts per bucket in `journal.md`.

## Step 3: verify, then try to refute

Read `references/scoring-and-verification.md`. Two passes:

Before either pass, apply the noise filters (playbook section 7) to every candidate, including those headed for the manual queue or the watch list. A company running a system the user does not work with and showing no sign of leaving it or a buyer clearly outside the size band goes into no file at all. **The manual queue is for promising leads a human must open, not for everything that was seen.**

1. **Verify.** Open the original page for every candidate. A search snippet, aggregator summary, or memory is not evidence. Confirm the page exists, says what the candidate claims, and carries a date. If server fetch is blocked, verify through the browser or an official API/RSS; note the route. Drop what fails.
2. **Refute.** For every candidate that survives, try to disprove it: is the company actually a competitor selling the same service, or a recruiter posting for someone else? Has the tender closed or been awarded? Did they already pick a vendor or go live? Is the poster a student or a vendor? Is the signal older than 12 months with nothing newer? A candidate is kept only if a source dated within the last 12 months still supports it. Closed tenders and already-awarded projects move to the **watch list**, not the shortlist.

Re-check the top five yourself even when agents verified them.

Size: when headcount is not published, look for size evidence (playbook section 6) and record what you found and where. Unknown size is not a reason to drop a lead with a strong signal: keep it, and list size in `unsourced`. A size clearly outside the band is a reason to drop it.

## Step 4: score and stage

Score each survivor 0 to 5 on pain, fit, timing, reachability, evidence, and compute the weighted 0 to 100 score from the reference file. Assign a stage (High intent, Problem aware, Trigger present, Potential fit). Below 50, or no cited pain/demand/timing signal, means it stays off the primary list. A bare ICP match is speculation.

Never state or imply that a prospect is interested, has consented, or will buy. Label them "potential client based on public signals."

**Account check.** Before drafting outreach, check each shortlisted company's current setup and existing relationships. When the suite's lead-account-research skill is installed, run it on the shortlist and use its accounts and people files: its suggested angle (integrate, replace, partner first, or step back) shapes the opener, and the candidates it finds through partner and agency client lists go back through Step 3. Without it, at least open the company's website and note in `caution` the booking, CRM or business tools it links to, the agency credited for the site, and the ties it names publicly: parent company, owners or investors, franchise, partners, key clients, suppliers or buying group, advisers, associations and awards. If `ICP_MODEL.md` lists the user's own relationships, mention any shared partner, adviser, investor, client or membership as an intro path. Legal or financial red flags go in `caution` for the user, never into outreach. A competitor already in the account lowers fit; say so.

## Step 5: build the watch list

Separately from the shortlist, keep dated facts that make a conversation timely later: a tender closed but not yet awarded, a company that announced an ERP go-live (post-go-live support), a support end date on their current system (e.g. Dynamics GP), an acquisition or new site, a funding round. Fact, not forecast: "RFP closed 21 Oct 2026, award not published" is a fact; "likely to struggle" is not.

## Step 6: draft outreach, never send

Read `references/outreach-rules.md`. For each shortlisted prospect:

- Pick the most natural channel already attached to the source (reply in the public thread, the company contact page, the tender's listed contact for questions, the poster's public professional profile), or a person and route from the people file when lead-account-research ran. Respect its email status: a pattern-guess email is never a cold-email route.
- Draft one opener under 90 words in the prospect's language, grounded only in the cited source. Sign it in the user's own style if known.
- On request, or for the top three in deep mode, build a one-page leave-behind from the prospect's own facts (claim ledger in the reference file).
- Run the legal check in the reference file for the prospect's country. When the channel needs consent the user may not have (cold email in Canada or Russia, for example), say so in `caution` and prefer the public thread or the company's own contact form.

If the user asks to send, that is a separate request needing their explicit approval per message, outside this skill.

## Step 7: write the outputs

Read `references/output-schema.md`. Write:

- `leads/leads-YYYY-MM-DD.csv`: one row per lead, including `evidence_url`, `evidence_checked` (always `no`; only a human sets it to `yes`), and `unsourced` (ICP criteria you could not verify for that row).
- `leads/watch-list-YYYY-MM-DD.csv`
- `leads/icp-gaps-YYYY-MM-DD.md`: criteria you could not source for most leads, which buckets and source types were covered, and what to change about the targeting. The next-run plan stays inside the ICP. If a wider ICP (bigger companies, other regions, other platforms) would help, offer it as a separate option and say that it changes the ICP.
- `leads/report-YYYY-MM-DD.html`: run `python3 <skill-dir>/scripts/build_report.py leads/leads-YYYY-MM-DD.csv --watch leads/watch-list-YYYY-MM-DD.csv --out leads/report-YYYY-MM-DD.html`. The script refuses rows without an http(s) evidence URL, scores out of range, or `evidence_checked=yes`; fix the data, do not bypass it.
- `manual-queue.md`: candidates that passed the noise filters but could not be opened, and sources that blocked, each with the exact search or URL.

When the suite's lead-report-pack skill is installed, hand it these files for the client-ready pack: a one-page summary, account briefs, a workbook and CRM import files.

Append to existing CSVs; never overwrite. In claude.ai, put the files in the outputs folder and present them.

## Step 8: report to the user

In this order, short: the number verified vs requested (and why, if fewer); the single strongest lead and its signal; the file paths; what is in the manual queue; one suggestion to widen or narrow the next run. If nothing was verified, say which buckets and source types were covered and which were not, and name the one change most likely to find leads next time. Do not narrate the search process.

## Modes

- **quick**: up to 10 leads, buckets 1, 2 and 5 only, no one-pagers.
- **standard** (default): up to 20 leads, all buckets.
- **deep**: up to 40 leads, all buckets, watch list, one-pagers for the top 3.
- **tenders**: public procurement only (see playbook), output adds closing date and submission route.
- **rescue**: companies with a failed or stalled ERP/CRM rollout (switching bucket weighted up).

If the user asks to hurry mid-run, switch to quick: stop open buckets, verify and score what you have, ship, and note which buckets were cut.

## Boundaries (non-negotiable)

- Public, intentionally shared business information only. No login walls, paywalls, CAPTCHAs, data brokers, leaked lists, private groups.
- No personal email or phone discovery. Use the contact route the source itself offers.
- Never infer or use protected traits. Name people only when they publicly posted the signal in a professional capacity.
- Paraphrase sources; quote at most a few words. Link every signal.
- Never send, post, apply, follow, connect or create CRM records.
