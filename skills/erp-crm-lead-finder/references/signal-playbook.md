# Signal playbook

How to find companies with a live ERP, CRM or workflow automation need, in any market. Adapt queries to the buyer's own words: an owner says "our spreadsheets are a mess", not "we need an ERP".

## Contents
1. The five buckets
2. Query phrasings (EN, FR, RU, and any other language)
3. Source map by market
4. Noise filters (learned the hard way)

## 1. The five buckets

| Bucket | What counts | Strongest sources |
|---|---|---|
| Explicit demand | Asking for an ERP/CRM, an implementer, quotes, or a tender | Tender portals, forum "looking for" posts, public project briefs, Odoo/Frappe forums |
| Pain | First-person description of the cost of the current setup | Reddit, Odoo/Frappe forums, review sites, LinkedIn posts |
| Workaround | Spreadsheets, double entry, scripts, manual reconciliation, a VA running inventory | Forums; job posts that list "maintain Excel inventory", "reconcile QuickBooks and Shopify" |
| Switching | Leaving a system, failed rollout, price or support complaints | Reviews (G2, Capterra, TrustRadius), forums, "alternative to X" threads, posts about a partner who vanished |
| Timing | A business event that makes ERP urgent now | Job posts for ERP admin or ERP project roles at small firms, funding, new site or acquisition, end of support on current system, new e-invoicing rules |

The best leads stack two buckets: a pain post plus a timing event at the same company.

## 2. Query phrasings

Combine with platform, industry and geography from the brief. Run each as its own search.

**English**
- Demand: "looking for Odoo partner", "need ERPNext implementer", "recommend an ERP for" + industry, "RFP ERP implementation", "request for proposals CRM"
- Pain: "outgrown QuickBooks", "our inventory spreadsheet", "double entry between Shopify and", "no visibility on stock"
- Workaround: "we use Excel to track orders", "Zapier glued together", "manual reconciliation every month"
- Switching: "migrating from NetSuite", "Salesforce too expensive small team", "our Odoo partner disappeared", "ERP implementation failed", "alternative to Dynamics GP"
- Timing: job titles "ERP administrator", "Odoo administrator", "ERP coordinator", "operations systems manager" at companies inside the brief's size band; "Dynamics GP end of support"; "new ERP system" inside job descriptions
- CRM and automation: "leads falling through the cracks", "nobody follows up on our leads", "copying data from our CRM into", "Zapier keeps breaking", "client onboarding is all manual", "HubSpot too expensive for a small agency"; "operations manager" or "RevOps" postings whose description mentions CRM cleanup or automation

**French**
- Demande: "cherche intégrateur Odoo", "appel d'offres PGI", "progiciel de gestion intégré implantation", "recherche partenaire ERP", "appel d'offres CRM"
- Douleur: "on gère tout sur Excel", "double saisie", "pas de visibilité sur les stocks", "on a dépassé QuickBooks"
- Changement: "migration vers Odoo", "remplacer notre ERP", "projet ERP échoué"
- Moment: "coordonnateur ERP", "nouvel ERP" dans une offre d'emploi, aides publiques à l'implantation d'un ERP (Québec: programme ESSOR, vérifier qu'il est toujours ouvert)
- CRM et automatisation: "on perd des leads", "relances clients à la main", "ressaisie entre le CRM et", "automatiser l'onboarding client"

**Russian**
- Спрос: "ищем внедренца Odoo", "тендер внедрение ERP", "нужен интегратор CRM", "альтернатива 1С внедрение"
- Боль: "всё ведём в Excel", "двойной ввод данных", "1С не справляется", "учёт склада вручную"
- Переход: "переход с 1С на Odoo", "миграция с 1С", "замена Битрикс24", "внедрение провалилось"
- Момент: вакансии "администратор ERP", "специалист по внедрению ERP" в небольших компаниях; новые филиалы, сделки
- CRM и автоматизация: "заявки теряются", "ручной перенос данных из CRM", "настроить автоматизацию в amoCRM", "Битрикс24 не справляется"

**Any other language**
Do not translate the English queries word for word. Work out how an owner in that market describes the problem, use the local names of the accounting and ERP systems small firms there outgrow, and search in that language. If you do not know the local phrasing or systems, ask the user, or research them first and say which you used.

## 3. Source map by market

Prefer the live page over snippets. Many of these block server fetches: use the browser, one page at a time.

The lists below are starting points, not limits. For a market not listed, first find that country's public procurement portal, its main job boards and the forums where owners talk business, verify each one, and record them in `journal.md`.

**Tenders (explicit demand, dated, public)**
- Canada: CanadaBuys, SEAO (Québec), municipal bidsandtenders.ca portals; MERX needs login (manual queue)
- US: SAM.gov, state and city procurement portals; aggregators (govly, bidnet, techbids) as pointers only
- UK/IE: Find a Tender, Contracts Finder, eTenders
- France/Belgium: BOAMP and regional marchés publics portals
- Russia/CIS: zakupki.gov.ru (access may depend on location)
Public buyers lean to large vendors. Small municipalities, school boards, transit agencies, colleges and nonprofits are the realistic ones; score fit honestly.

**Job boards (timing)**
- Indeed by country domain, LinkedIn Jobs, Glassdoor, hh.ru, Jooble
- Read the posting, not the title. The signal is in lines like "support the ERP upgrade", "new ERP system", "migration to Odoo". A search results page shows only titles; open each promising posting.

**Communities (pain, demand, switching)**
- r/Odoo, r/ERP, r/smallbusiness, r/Accounting, r/ecommerce, r/manufacturing
- Odoo community forum, discuss.frappe.io, ERPNext GitHub discussions
- vc.ru, Habr Q&A, public Telegram channels (RU); LinkedIn posts and forums (FR)

**Reviews (switching)**
- G2, Capterra, TrustRadius, Software Advice: recent low-star reviews of QuickBooks Enterprise, Sage, NetSuite, Dynamics GP, Zoho, Bitrix24 by identifiable small companies

**Company events (timing)**
- Local business press, funding and acquisition news, new warehouse or plant openings

**Competitor proof (find-similar)**
- Odoo/ERPNext partner case-study pages show which industries and sizes buy. Use them to choose industries and lookalikes. The partners themselves are never leads.

## 4. Noise filters

Drop on sight:
- Competitors: implementers, integrators and platform partners selling the same services as the user
- Recruiters posting for an unnamed client (a staffing agency describing its own operations is a valid lead)
- Software vendors hiring for their own product
- Large enterprises mid-program on SAP, Dynamics 365, Oracle, Workday, Infor or Epicor (job boards are full of these)
- Generic project manager roles with no ERP line in the description
- Partner directories and "top 10 ERP partners" listicles (the first page of most searches)
- Tenders closed and awarded (closed but unawarded go to the watch list)
- Signals older than 12 months with nothing newer (watch-list context at most)
