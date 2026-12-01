"""Tests for skills/erp-crm-lead-finder/scripts/build_report.py.

Run: python3 -m unittest discover -s tests
"""
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "erp-crm-lead-finder" / "scripts" / "build_report.py"
HEADER = ("company,website,country,language,size_estimate,size_source,industry,stage,score,pain,fit,timing,"
          "reachability,evidence,signal_bucket,signal,evidence_url,evidence_date,source_type,verified_via,channel,"
          "opener,caution,unsourced,evidence_checked,found_on").split(",")
WATCH_HEADER = ["company", "country", "event", "event_date", "source_url", "why_it_matters", "recheck_on"]


def lead(**over):
    row = dict.fromkeys(HEADER, "")
    row.update(company="Acme Distribution", country="Canada", language="EN", stage="High intent",
               score="85", pain="4", fit="5", timing="4", reachability="4", evidence="4",
               signal="Asks for an Odoo partner", evidence_url="https://example.com/thread/1",
               evidence_date="2026-11-20", channel="thread reply", opener="Hi, saw your post.",
               evidence_checked="no")
    row.update(over)
    return row


def watch(**over):
    row = dict(company="Gamma Foods", country="Canada", event="ERP RFP closed", event_date="2026-10-21",
               source_url="https://example.com/rfp/7", why_it_matters="Award not published", recheck_on="2027-01-15")
    row.update(over)
    return row


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


def run(leads, watch_rows=None):
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        write_csv(t / "leads.csv", HEADER, leads)
        cmd = [sys.executable, "-I", str(SCRIPT), str(t / "leads.csv"), "--out", str(t / "report.html")]
        if watch_rows is not None:
            write_csv(t / "watch.csv", WATCH_HEADER, watch_rows)
            cmd += ["--watch", str(t / "watch.csv")]
        p = subprocess.run(cmd, capture_output=True, text=True)
        report = (t / "report.html").read_text(encoding="utf-8") if (t / "report.html").exists() else None
        return p.returncode, p.stderr, report


class BuildReportTest(unittest.TestCase):
    def test_valid_leads_build_a_branded_report(self):
        code, err, html = run([lead()], [watch()])
        self.assertEqual(code, 0, err)
        self.assertIn("Acme Distribution", html)
        self.assertIn("href='https://example.com/rfp/7'", html)
        self.assertIn("Built with erp-crm-lead-finder by Filippov Group", html)

    def test_refuses_search_results_page_as_evidence(self):
        code, err, html = run([lead(evidence_url="https://www.google.com/search?q=odoo")])
        self.assertEqual(code, 1)
        self.assertIn("search-results page", err)
        self.assertIsNone(html)

    def test_refuses_non_web_evidence_url(self):
        code, err, _ = run([lead(evidence_url="javascript:alert(1)")])
        self.assertEqual(code, 1)
        self.assertIn("not an http(s) URL", err)

    def test_refuses_score_that_disagrees_with_sub_scores(self):
        code, err, _ = run([lead(score="40")])
        self.assertEqual(code, 1)
        self.assertIn("disagrees with sub-scores", err)

    def test_refuses_rows_marked_checked_by_a_human(self):
        code, err, _ = run([lead(evidence_checked="yes")])
        self.assertEqual(code, 1)
        self.assertIn("only a human sets 'yes'", err)

    def test_refuses_duplicate_companies(self):
        code, err, _ = run([lead(), lead()])
        self.assertEqual(code, 1)
        self.assertIn("duplicate company", err)

    def test_refuses_non_web_watch_list_url(self):
        code, err, html = run([lead()], [watch(source_url="javascript:alert(1)")])
        self.assertEqual(code, 1)
        self.assertIn("watch-list source_url is not an http(s) URL", err)
        self.assertIsNone(html)

    def test_escapes_html_from_scraped_fields(self):
        code, err, html = run([lead(company="<script>x</script> Ltd", signal="a <b>bold</b> claim")])
        self.assertEqual(code, 0, err)
        self.assertNotIn("<script>x", html)
        self.assertIn("&lt;script&gt;x&lt;/script&gt; Ltd", html)


if __name__ == "__main__":
    unittest.main()
