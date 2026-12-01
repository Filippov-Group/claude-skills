#!/usr/bin/env python3
"""Validate a leads CSV and render a standalone HTML report. Standard library only.

Usage:
  python3 build_report.py leads.csv [--watch watch.csv] --out report.html [--title "..."]
  python3 build_report.py leads.csv --check      # validate only

Refuses: rows without an http(s) evidence_url, search-results URLs as evidence,
sub-scores outside 0..5, a score that disagrees with its sub-scores by more than 2,
evidence_checked set to anything but "no" (only a human sets "yes", in the CSV, after
the report is built), missing required columns, and watch-list rows whose source_url
is not http(s). Only http(s) URLs are ever rendered as links.
"""
import argparse, csv, html, re, sys, datetime

REQUIRED = ["company", "country", "stage", "score", "pain", "fit", "timing", "reachability",
            "evidence", "signal", "evidence_url", "evidence_date", "channel", "opener", "evidence_checked"]
WEIGHTS = {"pain": 25, "fit": 25, "timing": 20, "reachability": 15, "evidence": 15}
SEARCH_URL = re.compile(r"(google\.[a-z.]+/search|bing\.com/search|duckduckgo\.com/\?|/jobs\?q=|search\?q=)", re.I)
WEB_URL = re.compile(r"^https?://", re.I)


def safe_url(u):
    """Return the URL only if it is http(s); anything else (javascript:, data:, file:) becomes empty."""
    u = (u or "").strip()
    return u if WEB_URL.match(u) else ""


def validate_watch(watch):
    errors = []
    for i, w in enumerate(watch, start=2):
        name = (w.get("company") or "").strip() or f"watch line {i}"
        if not safe_url(w.get("source_url")):
            errors.append(f"{name}: watch-list source_url is not an http(s) URL")
    return errors


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def validate(rows, allow_checked=False):
    errors = []
    if not rows:
        return ["no rows"]
    missing = [c for c in REQUIRED if c not in rows[0]]
    if missing:
        return ["missing columns: " + ", ".join(missing)]
    seen = set()
    for i, r in enumerate(rows, start=2):
        name = r["company"].strip() or f"line {i}"
        url = r["evidence_url"].strip()
        if not safe_url(url):
            errors.append(f"{name}: evidence_url is not an http(s) URL")
        elif SEARCH_URL.search(url):
            errors.append(f"{name}: evidence_url is a search-results page, use the specific page")
        try:
            subs = {k: float(r[k]) for k in WEIGHTS}
            score = float(r["score"])
        except ValueError:
            errors.append(f"{name}: score or sub-score is not a number")
            continue
        for k, v in subs.items():
            if not 0 <= v <= 5:
                errors.append(f"{name}: {k}={v} outside 0..5")
        calc = sum(subs[k] / 5 * w for k, w in WEIGHTS.items())
        if abs(calc - score) > 2:
            errors.append(f"{name}: score {score:g} disagrees with sub-scores ({calc:.0f})")
        if not allow_checked and r["evidence_checked"].strip().lower() != "no":
            errors.append(f"{name}: evidence_checked must be 'no' when generated; only a human sets 'yes'")
        key = name.lower()
        if key in seen:
            errors.append(f"{name}: duplicate company")
        seen.add(key)
    return errors


def band(s):
    return "strong" if s >= 80 else "promising" if s >= 65 else "plausible" if s >= 50 else "excluded"


CSS = """
:root{--bg:#f4f5f6;--fg:#08090a;--muted:#5b616a;--card:#fff;--line:rgba(8,9,10,.1);--strong:#1f7a4d;--promising:#9a6400;--plausible:#5b616a;--accent:#08090a}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#08090a;--fg:#f2f3f4;--muted:#8b9199;--card:#0e1012;--line:rgba(255,255,255,.08);--strong:#5cc28f;--promising:#e0a43a;--plausible:#8b9199;--accent:#f2f3f4}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
main{max-width:980px;margin:0 auto;padding:32px 20px}h1{font-size:26px;margin:0 0 4px}h2{font-size:18px;margin:32px 0 12px}
.meta{color:var(--muted);font-size:13px}.stats{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}
.stat{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px}.stat b{display:block;font-size:22px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:12px 0}
.head{display:flex;justify-content:space-between;gap:12px;align-items:baseline}.co{font-weight:600;font-size:16px}
.score{font-weight:700;font-size:18px}.strong{color:var(--strong)}.promising{color:var(--promising)}.plausible{color:var(--plausible)}
.tag{font-size:12px;color:var(--muted)}dl{display:grid;grid-template-columns:120px 1fr;gap:4px 12px;margin:10px 0 0}dt{color:var(--muted);font-size:13px}dd{margin:0}
a{color:var(--accent);text-underline-offset:2px}.opener{white-space:pre-wrap;background:var(--bg);border-left:3px solid var(--line);padding:8px 10px;border-radius:4px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top}
.wrap{overflow-x:auto}footer{margin-top:32px;color:var(--muted);font-size:13px}
@media print{.card{break-inside:avoid}}
"""


def e(s):
    return html.escape((s or "").strip())


def render(rows, watch, title):
    rows = sorted(rows, key=lambda r: -float(r["score"]))
    shortlist = [r for r in rows if float(r["score"]) >= 50]
    today = datetime.date.today().isoformat()
    counts = {b: sum(1 for r in shortlist if band(float(r["score"])) == b) for b in ("strong", "promising", "plausible")}
    countries = sorted({r["country"].strip() for r in shortlist if r["country"].strip()})
    out = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>",
           f"<title>{e(title)}</title><style>{CSS}</style></head><body><main>",
           f"<h1>{e(title)}</h1><div class=meta>Generated {today}. Potential clients based on public signals. Nobody listed has been contacted or has expressed interest in the user's services.</div>",
           "<div class=stats>",
           f"<div class=stat><b>{len(shortlist)}</b>leads scored 50+</div>",
           f"<div class=stat><b class=strong>{counts['strong']}</b>strong (80+)</div>",
           f"<div class=stat><b class=promising>{counts['promising']}</b>promising (65 to 79)</div>",
           f"<div class=stat><b>{len(watch)}</b>on watch list</div>",
           f"<div class=stat><b>{len(countries)}</b>countries</div></div>",
           "<h2>Shortlist</h2>"]
    for r in shortlist:
        s = float(r["score"])
        out.append(f"<div class=card><div class=head><div><div class=co>{e(r['company'])}</div>"
                   f"<div class=tag>{e(r.get('industry'))} · {e(r['country'])} · {e(r.get('size_estimate'))} · {e(r['stage'])}</div></div>"
                   f"<div class='score {band(s)}'>{s:.0f}</div></div><dl>"
                   f"<dt>Signal</dt><dd>{e(r['signal'])}</dd>"
                   f"<dt>Evidence</dt><dd><a href='{e(safe_url(r['evidence_url']))}' target=_blank rel=noopener>{e(r.get('source_type') or 'source')}</a> · {e(r['evidence_date'])} · checked by human: {e(r['evidence_checked'])}</dd>"
                   f"<dt>Channel</dt><dd>{e(r['channel'])}</dd>"
                   + (f"<dt>Caution</dt><dd>{e(r.get('caution'))}</dd>" if (r.get('caution') or '').strip() else "")
                   + (f"<dt>Not verified</dt><dd>{e(r.get('unsourced'))}</dd>" if (r.get('unsourced') or '').strip() else "")
                   + f"<dt>Opener</dt><dd class=opener>{e(r['opener'])}</dd></dl></div>")
    if watch:
        out.append("<h2>Watch list</h2><div class=wrap><table><tr><th>Company</th><th>Event</th><th>Date</th><th>Why it matters</th><th>Recheck</th></tr>")
        for w in sorted(watch, key=lambda w: w.get("event_date", ""), reverse=True):
            link = safe_url(w.get("source_url"))
            co = f"<a href='{e(link)}' target=_blank rel=noopener>{e(w.get('company'))}</a>" if link else e(w.get("company"))
            out.append(f"<tr><td>{co}<br><span class=tag>{e(w.get('country'))}</span></td>"
                       f"<td>{e(w.get('event'))}</td><td>{e(w.get('event_date'))}</td><td>{e(w.get('why_it_matters'))}</td><td>{e(w.get('recheck_on'))}</td></tr>")
        out.append("</table></div>")
    out.append("<footer>Every lead links to the public page it came from. Open each link before outreach and set evidence_checked to yes in the CSV once confirmed. Drafts only: nothing has been sent.<br>Built with erp-crm-lead-finder by Filippov Group.</footer></main></body></html>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("leads")
    ap.add_argument("--watch")
    ap.add_argument("--out")
    ap.add_argument("--title", default="ERP/CRM prospects")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--allow-checked", action="store_true", help="re-render a CSV a human has already reviewed")
    a = ap.parse_args()
    rows = load(a.leads)
    errs = validate(rows, a.allow_checked)
    if errs:
        print("REFUSED:\n- " + "\n- ".join(errs), file=sys.stderr)
        sys.exit(1)
    print(f"OK: {len(rows)} rows valid")
    if a.check:
        return
    if not a.out:
        sys.exit("--out required unless --check")
    watch = load(a.watch) if a.watch else []
    werrs = validate_watch(watch)
    if werrs:
        print("REFUSED:\n- " + "\n- ".join(werrs), file=sys.stderr)
        sys.exit(1)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(render(rows, watch, a.title))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
