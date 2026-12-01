# Output schema

## Layout
```
leads/
  leads-YYYY-MM-DD.csv
  watch-list-YYYY-MM-DD.csv
  icp-gaps-YYYY-MM-DD.md
  report-YYYY-MM-DD.html
  one-pagers/<company-slug>-page.html, <company-slug>-email.txt   (optional)
journal.md        queries run, sources with dates, decisions, counts per bucket
manual-queue.md   sources needing a human, with the exact search to run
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
