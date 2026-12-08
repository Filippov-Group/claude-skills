# Output schema

## Layout
```
leads/
  leads-YYYY-MM-DD.csv
  watch-list-YYYY-MM-DD.csv
  icp-gaps-YYYY-MM-DD.md
  report-YYYY-MM-DD.html
  one-pagers/<company-slug>-page.html, <company-slug>-email.txt   (optional)
  candidates-YYYY-MM-DD-<source-skill>.csv   (written by the suite's source skills, when used)
  accounts-YYYY-MM-DD.csv, people-YYYY-MM-DD.csv, partners-YYYY-MM-DD.csv   (written by lead-account-research, when used)
  pack-YYYY-MM-DD/   (written by lead-report-pack, when used)
journal.md        queries run, sources with dates, decisions, counts per bucket and source type
manual-queue.md   promising candidates and sources needing a human, with the exact search to run
```
Append to existing CSVs, never overwrite. A lead earns its own folder only after a real interaction.

## leads CSV columns (header row exactly)
```
company,website,country,language,size_estimate,size_source,industry,stage,score,pain,fit,timing,reachability,evidence,signal_bucket,signal,evidence_url,evidence_date,source_type,verified_via,channel,opener,caution,unsourced,evidence_checked,found_on
```
- `score`: 0 to 100, consistent with the five 0 to 5 sub-scores
- `signal`: one-line paraphrase of what the page says, no long quotes
- `evidence_url`: the one specific page a human opens to check this row; never a search-results URL
- `evidence_date`: YYYY-MM-DD, or "unknown"
- `verified_via`: fetch | browser | api | rss
- `unsourced`: semicolon-separated ICP criteria not verified for this row; empty means every criterion was checked
- `evidence_checked`: always `no`. Only a human changes it to `yes` after opening the URL.
- `found_on`: run date

## watch-list CSV columns
```
company,country,event,event_date,source_url,why_it_matters,recheck_on
```

## icp-gaps file
```
# ICP gaps, YYYY-MM-DD
Query run: ...
Leads returned: N, criteria requested: M
| Criterion | Sourced for | Verdict |
Therefore: what to change about the targeting next run.
```

## Candidates format (shared with the source skills)

Raw candidates from Step 2, before verification. The suite's source skills (forum-lead-signals, switching-lead-signals, job-post-lead-signals, tender-lead-signals, company-event-lead-signals) write this format to `leads/candidates-YYYY-MM-DD-<skill name>.csv`, appended, never overwritten. Use it for your own raw candidates too.
```
company,company_url,country_region,signal_bucket,signal,source_type,source_url,signal_date,opened,size_evidence,fit_notes,doubts,found_by
```
- `signal_bucket`: one of demand, pain, workaround, switching, timing
- `signal`: one line in your own words
- `signal_date`: YYYY-MM-DD as shown on the page. When the page shows only a relative age ("3 weeks ago"), count back from the date the page was read and write "approximate date" in `doubts`. Blank only when the page shows no date or age at all.
- `opened`: yes (the page was opened and read), snippet (seen only in a search result) or blocked (the page could not be opened)
- `size_evidence`: headcount and where it was seen, or "unknown"
- `found_by`: the skill or step that found it

Merging: read every candidates file for the run date, drop duplicates by company (keep every evidence row), and send all of them through Step 3. Posts by the same username on different sites may be merged as probably the same poster, marked so in `doubts`; never use that to find out who the poster is. A company recorded as "unnamed: <description>" stays unnamed unless a public page names it. A row with `opened` = snippet or blocked is never a verified lead until the page is opened.

## manual-queue file
```
# Check these yourself, YYYY-MM-DD
| Priority | Company or source | What was seen | Open | What to check |
```
Only candidates that passed the noise filters, plus sources that blocked, each with the exact search or URL to open.

