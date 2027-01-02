# TODO / PENDING SOURCES — VOLUNTEER, ARCHIVIST & COUNSEL TRACKER

**Repository:** `turtle-island-ca-nu-nunavut-inuit-master-litigation` | **Updated:** 2026-12-30
**Purpose:** Central public worklist (local + GitHub-ready) so volunteer researchers, law students, archivists, and counsel can locate and submit every PDF, CSV, transcript, OCR pass, or verification item that automated polite harvesting could not retrieve (zero anti-bot/CAPTCHA/TLS bypasses!).
**CSV Twin:** [`PENDING_ITEMS_TRACKER.csv`](PENDING_ITEMS_TRACKER.csv) | **Full Gap Log:** [`../00_Master_Knowledge_Base/Counsel_Research_Gaps_and_Negative_Exclusion_Log.md`](../00_Master_Knowledge_Base/Counsel_Research_Gaps_and_Negative_Exclusion_Log.md)

---

## Priority Pending Items

| ID | Priority | Type | Missing Source / Action | Reason / Current Status |
| :--- | :---: | :--- | :--- | :--- |
| **`TODO-001`** | `P1_HIGH` | `PDF_JUDGMENT` | Mikisew Cree First Nation v. Canada (GG in Council), [2018] 2 S.C.R. 765, 2018 SCC 40 (Docket 37441) — FULL multi-opinion judgment PDF | HTTP 403 (bot filter; Case in Brief captured as NUN-SRC-060.pdf) |
| **`TODO-002`** | `P1_HIGH` | `PDF_JUDGMENT` | Anderson v. Canada (Attorney General), 2016 NLTD(G) 179 (Docket 200701T4955CCP / 200701T5423CCP, Nov. 7, 2016) — $50M NL Residential Schools Settlement Approval | HTTP 404 (path moved; pub.nl.ca timed out) |
| **`TODO-003`** | `P1_HIGH` | `OPEN_DATA_CSV` | NRCan Extractive Sector Transparency Measures Act (ESTMA) Bulk Payment CSV (~50 MB) | HTTP 202 (CDN/JS challenge — no bypass attempted) |
| **`TODO-004`** | `P1_HIGH` | `OPEN_DATA_ZIP` | Lobbying Registry — Registrations ZIP/CSV (1996-present) | HTTP 403 (automated client blocked — no bypass attempted) |
| **`TODO-005`** | `P1_HIGH` | `OPEN_DATA_ZIP` | Lobbying Registry — Monthly Communication Reports ZIP/CSV | HTTP 403 (automated client blocked — no bypass attempted) |
| **`TODO-006`** | `P1_HIGH` | `PUBLIC_ACCOUNTS` | Public Accounts of Canada (Vol. 1 s. 6) & FCSAP Annual Reports — verify multi-year cumulative Nunavut contaminated-site liabilities vs. single-year TBS FCSI snapshot ($44,711,820.65) | SSL_CERT_VERIFY_FAILED (tpsgc) / HTTP 404 (canada.ca) |
| **`TODO-007`** | `P1_HIGH` | `STATUTE_XML` | Justice Laws Canada Official Consolidated Acts (17 URLs: IAA, NuPPAA, NLCA Act, Nunavut Act, Fisheries, SARA, CEPA, CNWA, UNDA, Constitution 1867/1982, etc.) | HTTP 403 (all 17 Justice Laws URLs in Phase F1) |
| **`TODO-008`** | `P1_HIGH` | `GAZETTE_MONITOR` | Canada Gazette Part II — Weekly monitor for SI/2026-* or SI/2027-* Orders in Council proclaiming S.C. 2026, c. 36 ss. 93, 117(1)-(2), 158, 214, 260, 288, 303, 358 | ONGOING (none registered publicly as of 2026-12-30) |
| **`TODO-009`** | `P2_MEDIUM` | `TRANSCRIPT` | Special Senate Committee on Bill C-39 (Dec. 2026) transcripts — retrieve verbatim remarks by Sen. Nancy Karetak-Lindell (verify Giant Mine quote) | NOT_YET_HARVESTED (Chamber 108db-116db checked — no Chamber floor speech) |
| **`TODO-010`** | `P2_MEDIUM` | `INSOLVENCY_DOCKET` | FTI Consulting Baffinland CCAA Monitor Portal (Orders, Reports, SISP, DIP terms, stay expiry Mar. 31, 2027) | SSL_CERT_VERIFY_FAILED (Phase F1 — no TLS bypass) |
| **`TODO-011`** | `P2_MEDIUM` | `UN_PDF` | UN OHCHR / CERD / UNPFII / UNDRIP official PDFs (4 URLs) | HTTP 403 (Phase F1) |
| **`TODO-012`** | `P2_MEDIUM` | `OCR_RELEASE_PIN` | OCR / text-pin exact release clauses in scanned PDFs: NUN-SRC-048 (McLean 227 pp.), NUN-SRC-056 (NTI 2015 56 pp.), NUN-SRC-058 (Brown 2018 ONSC 3429 28 pp.) | ALL 4 SCANNED PDFS OCR COMPLETE locally (NUN-SRC-048/049/056/058 in 99_Archives_and_Manifests/ocr_extracts/ + OCR_RELEASE_CLAUSE_DIGEST.md); awaiting counsel verbatim check against original images |
| **`TODO-013`** | `P2_MEDIUM` | `OPEN_DATA_CSV` | Nutrition North Canada (CIRNAC) community subsidy rates & retailer pass-through reports | NOT_FOUND_ON_OPEN_CANADA_API |
| **`TODO-014`** | `P2_MEDIUM` | `SEC_SEDAR` | SEDAR+ / SEC filings: Wheaton Precious Metals (Goose stream US$125M / B2Gold US$46M buyback), Agnico Eagle, B2Gold, MMG, Orano, OSC 2014 Waheed & Walter dismissal reasons | NOT_YET_HARVESTED |
| **`TODO-015`** | `P2_MEDIUM` | `ARCHIVES_ATIP` | LAC RG10 / RG13 / RG15 / RG22 / RG29 / RG85, HBCA, NCTR, QTC, CIA FOIA CREST, US NARA (DEW Line FOX-M/CAM-M/DYE-M), Anglican/Oblate/Moravian Archives | ATIP / FOIA / IN-PERSON_ARCHIVAL_REQUEST |
| **`TODO-016`** | `P1_HUMAN_GATE` | `COUNSEL_SIGNOFF` | Qualified Canadian Counsel Retainer, Release-Bar Audit & Sign-Off | HUMAN_ONLY_GATE (0 vectors marked VERIFIED until signed) |
| **`TODO-017`** | `P3_LOW` | `GITHUB_AUTH` | Authenticate GlobalRestitutionAlliance (GRA) account + obtain TRIPLE AUTHORIZATION before creating/pushing 7 offending-nation repos or pushing Nunavut repo | ACTIVE gh account is R03LV1S (do NOT cross-commit!) |

## Detailed Retrieval Instructions

### TODO-001 — Mikisew Cree First Nation v. Canada (GG in Council), [2018] 2 S.C.R. 765, 2018 SCC 40 (Docket 37441) — FULL multi-opinion judgment PDF
- **Priority:** `P1_HIGH` · **Type:** `PDF_JUDGMENT` · **Linked Vectors:** `INU-VEC-0002;0004;0009;0142`
- **Target URL / Location:** `https://decisions.scc-csc.ca/scc-csc/scc-csc/en/item/17288/index.do ; https://scc-csc.lexum.com/scc-csc/scc-csc/en/item/17337/index.do`
- **Failure / Block Reason:** HTTP 403 (bot filter; Case in Brief captured as NUN-SRC-060.pdf)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-069.pdf`
- **Instructions:** Download manually via browser from SCC/CanLII; VERIFIED: cso-dce Part 1 = 2016 ABlawg comment (relabeled NUN-SRC-045) AND Part 2 = unrelated 2009 Manitoba consultation policy PDF (do NOT save!).

### TODO-002 — Anderson v. Canada (Attorney General), 2016 NLTD(G) 179 (Docket 200701T4955CCP / 200701T5423CCP, Nov. 7, 2016) — $50M NL Residential Schools Settlement Approval
- **Priority:** `P1_HIGH` · **Type:** `PDF_JUDGMENT` · **Linked Vectors:** `INU-VEC-0249`
- **Target URL / Location:** `https://www.court.nl.ca/supreme/general/decisions/2016/2016nltdg179.pdf`
- **Failure / Block Reason:** HTTP 404 (path moved; pub.nl.ca timed out)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-070.pdf`
- **Instructions:** Check CanLII NLSC archive or Koskie Minsky (kmlaw.ca) / NL Supreme Court registry.

### TODO-003 — NRCan Extractive Sector Transparency Measures Act (ESTMA) Bulk Payment CSV (~50 MB)
- **Priority:** `P1_HIGH` · **Type:** `OPEN_DATA_CSV` · **Linked Vectors:** `INU-VEC-0064;0065;0066;0067;0225`
- **Target URL / Location:** `https://natural-resources.canada.ca/estma-data ; https://dv-vd.cloud.statcan.ca/71-607-x2022008_en`
- **Failure / Block Reason:** HTTP 202 (CDN/JS challenge — no bypass attempted)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-071_estma.csv`
- **Instructions:** Open in desktop browser, click 'Download CSV', filter Nunavut/NWT/QC/NL projects (Agnico Eagle, B2Gold, Baffinland, MMG, Orano, Glencore, Vale).

### TODO-004 — Lobbying Registry — Registrations ZIP/CSV (1996-present)
- **Priority:** `P1_HIGH` · **Type:** `OPEN_DATA_ZIP` · **Linked Vectors:** `INU-VEC-0243;0246;0247`
- **Target URL / Location:** `https://lobbycanada.gc.ca/media/zwcjycef/registrations_enregistrements_ocl_cal.zip`
- **Failure / Block Reason:** HTTP 403 (automated client blocked — no bypass attempted)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-072_lobby_reg.zip`
- **Instructions:** Open in browser or via open.canada.ca portal; cross-check mining/energy/PE lobbying of Carney, LeBlanc, MacKinnon, Hodgson, Hajdu, PCO (2025-2026).

### TODO-005 — Lobbying Registry — Monthly Communication Reports ZIP/CSV
- **Priority:** `P1_HIGH` · **Type:** `OPEN_DATA_ZIP` · **Linked Vectors:** `INU-VEC-0243;0246;0247`
- **Target URL / Location:** `https://lobbycanada.gc.ca/media/mqbbmaqk/communications_ocl_cal.zip`
- **Failure / Block Reason:** HTTP 403 (automated client blocked — no bypass attempted)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-073_lobby_com.zip`
- **Instructions:** Pair with TODO-004 to identify exact DPOH meeting dates ahead of Bill C-5 (2025) & Bill C-39 (2026).

### TODO-006 — Public Accounts of Canada (Vol. 1 s. 6) & FCSAP Annual Reports — verify multi-year cumulative Nunavut contaminated-site liabilities vs. single-year TBS FCSI snapshot ($44,711,820.65)
- **Priority:** `P1_HIGH` · **Type:** `PUBLIC_ACCOUNTS` · **Linked Vectors:** `INU-VEC-0070;0076;0301-1108`
- **Target URL / Location:** `https://www.tpsgc-pwgsc.gc.ca/recgen/cpc-pac/2025/vol1/s6/pe-el-eng.html ; https://www.canada.ca/en/environment-climate-change/services/federal-contaminated-sites/annual-reports.html`
- **Failure / Block Reason:** SSL_CERT_VERIFY_FAILED (tpsgc) / HTTP 404 (canada.ca)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-074_pac.pdf`
- **Instructions:** Download PDF manually; reconcile XML AnnualData_* fields in NUN-SRC-067/068 against audited Public Accounts environmental-liability tables.

### TODO-007 — Justice Laws Canada Official Consolidated Acts (17 URLs: IAA, NuPPAA, NLCA Act, Nunavut Act, Fisheries, SARA, CEPA, CNWA, UNDA, Constitution 1867/1982, etc.)
- **Priority:** `P1_HIGH` · **Type:** `STATUTE_XML` · **Linked Vectors:** `INU-VEC-0002..0045`
- **Target URL / Location:** `https://laws-lois.justice.gc.ca/eng/`
- **Failure / Block Reason:** HTTP 403 (all 17 Justice Laws URLs in Phase F1)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/`
- **Instructions:** Download official PDFs or GitHub justice-laws XML dumps manually; note Bill C-39 & C-5 Royal Assent ARE already captured locally (NUN-SRC-041/042).

### TODO-008 — Canada Gazette Part II — Weekly monitor for SI/2026-* or SI/2027-* Orders in Council proclaiming S.C. 2026, c. 36 ss. 93, 117(1)-(2), 158, 214, 260, 288, 303, 358
- **Priority:** `P1_HIGH` · **Type:** `GAZETTE_MONITOR` · **Linked Vectors:** `INU-VEC-0009;0243`
- **Target URL / Location:** `https://gazette.gc.ca/rp-pr/p2/index-eng.html`
- **Failure / Block Reason:** ONGOING (none registered publicly as of 2026-12-30)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/`
- **Instructions:** CRITICAL: proclamation of s. 117(2) activates FCA s. 28(1)(a) & s. 115(1) retroactive transfer of pending Trial Division JRs!

### TODO-009 — Special Senate Committee on Bill C-39 (Dec. 2026) transcripts — retrieve verbatim remarks by Sen. Nancy Karetak-Lindell (verify Giant Mine quote)
- **Priority:** `P2_MEDIUM` · **Type:** `TRANSCRIPT` · **Linked Vectors:** `INU-VEC-0008;0243`
- **Target URL / Location:** `https://sencanada.ca/en/committees/`
- **Failure / Block Reason:** NOT_YET_HARVESTED (Chamber 108db-116db checked — no Chamber floor speech)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-075_sen_comm.html`
- **Instructions:** Search Special Senate Committee studying Bill C-39 (referred Dec. 10, 2026; reported unamended Dec. 15, 2026).

### TODO-010 — FTI Consulting Baffinland CCAA Monitor Portal (Orders, Reports, SISP, DIP terms, stay expiry Mar. 31, 2027)
- **Priority:** `P2_MEDIUM` · **Type:** `INSOLVENCY_DOCKET` · **Linked Vectors:** `INU-VEC-0061;0062`
- **Target URL / Location:** `https://cfcanada.fticonsulting.com/baffinland/`
- **Failure / Block Reason:** SSL_CERT_VERIFY_FAILED (Phase F1 — no TLS bypass)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-076_baffinland_ccaa.pdf`
- **Instructions:** Download Initial Order, EDC DIP term sheet, SISP Order & latest Monitor Report via browser.

### TODO-011 — UN OHCHR / CERD / UNPFII / UNDRIP official PDFs (4 URLs)
- **Priority:** `P2_MEDIUM` · **Type:** `UN_PDF` · **Linked Vectors:** `INU-VEC-0081..0089`
- **Target URL / Location:** `https://www.ohchr.org/ ; https://social.desa.un.org/`
- **Failure / Block Reason:** HTTP 403 (Phase F1)
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/`
- **Instructions:** Download official PDFs manually for Phase G citation verification.

### TODO-012 — OCR / text-pin exact release clauses in scanned PDFs: NUN-SRC-048 (McLean 227 pp.), NUN-SRC-056 (NTI 2015 56 pp.), NUN-SRC-058 (Brown 2018 ONSC 3429 28 pp.)
- **Priority:** `P2_MEDIUM` · **Type:** `OCR_RELEASE_PIN` · **Linked Vectors:** `INU-VEC-0033;0051;0101`
- **Target URL / Location:** `LOCAL: 03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-{048,056,058}.pdf`
- **Failure / Block Reason:** ALL 4 SCANNED PDFS OCR COMPLETE locally (NUN-SRC-048/049/056/058 in 99_Archives_and_Manifests/ocr_extracts/ + OCR_RELEASE_CLAUSE_DIGEST.md); awaiting counsel verbatim check against original images
- **Where to Save:** `99_Archives_and_Manifests/ocr_extracts/`
- **Instructions:** Run local OCR (CPU) and have counsel verify verbatim release wording before filing.

### TODO-013 — Nutrition North Canada (CIRNAC) community subsidy rates & retailer pass-through reports
- **Priority:** `P2_MEDIUM` · **Type:** `OPEN_DATA_CSV` · **Linked Vectors:** `INU-VEC-0078;0130`
- **Target URL / Location:** `https://www.nutritionnorthcanada.gc.ca/`
- **Failure / Block Reason:** NOT_FOUND_ON_OPEN_CANADA_API
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/NUN-SRC-077_nnc.csv`
- **Instructions:** Retrieve quarterly subsidy tables & verify North West Company Inc. class-action filing status.

### TODO-014 — SEDAR+ / SEC filings: Wheaton Precious Metals (Goose stream US$125M / B2Gold US$46M buyback), Agnico Eagle, B2Gold, MMG, Orano, OSC 2014 Waheed & Walter dismissal reasons
- **Priority:** `P2_MEDIUM` · **Type:** `SEC_SEDAR` · **Linked Vectors:** `INU-VEC-0064;0065;0242;0247`
- **Target URL / Location:** `https://www.sedarplus.ca/ ; https://www.sec.gov/edgar/`
- **Failure / Block Reason:** NOT_YET_HARVESTED
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/`
- **Instructions:** Always confirm 2014 OSC panel DISMISSED allegations re: QIA royalty rates.

### TODO-015 — LAC RG10 / RG13 / RG15 / RG22 / RG29 / RG85, HBCA, NCTR, QTC, CIA FOIA CREST, US NARA (DEW Line FOX-M/CAM-M/DYE-M), Anglican/Oblate/Moravian Archives
- **Priority:** `P2_MEDIUM` · **Type:** `ARCHIVES_ATIP` · **Linked Vectors:** `ALL_HISTORICAL_VECTORS`
- **Target URL / Location:** `See 00_Master_Knowledge_Base/Master_Bibliography_Archives_and_Primary_Accounts.md`
- **Failure / Block Reason:** ATIP / FOIA / IN-PERSON_ARCHIVAL_REQUEST
- **Where to Save:** `03_Evidentiary_Exhibits/Immutable_Ledger/`
- **Instructions:** Use drafted request schedules in 02_Discovery_and_Evidentiary/01_Master_ATIP_FOIA_and_Archival_Production_Plan.md.

### TODO-016 — Qualified Canadian Counsel Retainer, Release-Bar Audit & Sign-Off
- **Priority:** `P1_HUMAN_GATE` · **Type:** `COUNSEL_SIGNOFF` · **Linked Vectors:** `ALL_VECTORS`
- **Target URL / Location:** `LOCAL: 99_Archives_and_Manifests/LEGAL_ACCURACY_REVIEW_CHECKLIST.md`
- **Failure / Block Reason:** HUMAN_ONLY_GATE (0 vectors marked VERIFIED until signed)
- **Where to Save:** `99_Archives_and_Manifests/LEGAL_ACCURACY_REVIEW_CHECKLIST.md`
- **Instructions:** NO pleading in 01-07 may be filed or cited publicly as legal advice before counsel sign-off.

### TODO-017 — Authenticate GlobalRestitutionAlliance (GRA) account + obtain TRIPLE AUTHORIZATION before creating/pushing 7 offending-nation repos or pushing Nunavut repo
- **Priority:** `P3_LOW` · **Type:** `GITHUB_AUTH` · **Linked Vectors:** `ALL_REPOS`
- **Target URL / Location:** `See AGENTS.md §§1-3`
- **Failure / Block Reason:** ACTIVE gh account is R03LV1S (do NOT cross-commit!)
- **Where to Save:** `N/A`
- **Instructions:** 7 sister offending-nation repos (gb/fr/dk/es/pt/va/us) sit locally in W:\Legal\US_TURTLE_ISLAND_NATIVES\ with 0 remotes.

---

## How Volunteers Submit a Found Source (Chain-of-Custody Rules)

1. **Authentic public/official sources only** — zero pirated, forged, or altered files; zero anti-bot bypasses.
2. **Compute FIPS 180-4 SHA-256** (`sha256sum <file>` or PowerShell `Get-FileHash -Algorithm SHA256 <file>`).
3. **Create sidecar `<ID>.meta.json`** recording `source_id`, `portal_name`, `requested_url`, `final_url`, `http_status`, `bytes`, `sha256`, `captured_at`, `custodian`, `evidentiary_status: "PUBLIC_CAPTURE_UNAUTHENTICATED"`, `artifact_file`.
4. **Never mark anything `VERIFIED`** — only qualified Canadian counsel can authorize upgrading a record past `PUBLIC_CAPTURE_UNAUTHENTICATED`.
5. **Re-run:** `python .antigravity/tools/build_nunavut_framework.py && python .antigravity/tools/audit_completeness.py && python .antigravity/tools/generate_sha256_manifest.py`.
