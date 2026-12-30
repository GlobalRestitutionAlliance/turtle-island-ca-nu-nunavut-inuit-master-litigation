#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates formal legal-draft Markdown + DOCX pairs across directories 01-07
for qualified Canadian counsel review.

HARD GUARDRAILS:
- Every single draft carries a prominent DRAFT / NOT FILED / NOT LEGAL ADVICE banner.
- ZERO fabricated court file numbers, docket numbers, quotes, or damages dollar claims.
- All unverified citations explicitly tagged [PENDING_PRIMARY_SOURCE].
- Strictly formal legal register.
- Strict Unix LF (\n) for Markdown/CSV/Cypher; clean python-docx layout for DOCX.
"""
import csv
import pathlib
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
GEN_DATE = "2026-12-30"

BANNER = (
    "> **DRAFT FOR QUALIFIED CANADIAN COUNSEL REVIEW — NOT FILED — NOT LEGAL ADVICE**  \n"
    "> *Reviewing Counsel:* `_______________________________` | *Date:* `____________` | *Status:* `DRAFT_PENDING_PHASE_H_REVIEW`  \n"
    "> *Evidentiary Notice:* Every assertion citing `[PENDING_PRIMARY_SOURCE]` must be verified against a locally hashed primary artifact "
    "before filing or external reliance. Damages remain `UNQUANTIFIED_PENDING_FORENSIC_ACCOUNTING`."
)

def write_md_and_docx(rel_no_ext: str, title: str, subtitle: str, sections: list):
    md_path = REPO_ROOT / f"{rel_no_ext}.md"
    docx_path = REPO_ROOT / f"{rel_no_ext}.docx"
    md_path.parent.mkdir(parents=True, exist_ok=True)

    # Markdown
    md_lines = [f"# {title}", "", f"**{subtitle}**  ", f"**Generated:** {GEN_DATE} | **Repository:** `turtle-island-ca-nu-nunavut-inuit-master-litigation`", "", BANNER, ""]
    for heading, paras in sections:
        md_lines.append(f"## {heading}")
        md_lines.append("")
        for p in paras:
            md_lines.append(p)
            md_lines.append("")
    md_path.write_text("\n".join(md_lines).replace("\r\n", "\n"), encoding="utf-8", newline="\n")

    # DOCX
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.85)
        s.bottom_margin = Inches(0.85)
        s.left_margin = Inches(0.95)
        s.right_margin = Inches(0.95)
        hdr = s.header.paragraphs[0]
        hdr.text = "DRAFT FOR QUALIFIED CANADIAN COUNSEL REVIEW — NOT FILED — NOT LEGAL ADVICE"
        hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in hdr.runs:
            run.font.size = Pt(8)
            run.font.color.rgb = RGBColor(0x88, 0x00, 0x00)
            run.bold = True

    tp = doc.add_paragraph()
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = tp.add_run(title)
    tr.bold = True
    tr.font.name = "Georgia"
    tr.font.size = Pt(15)

    sp = doc.add_paragraph()
    sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sr = sp.add_run(subtitle)
    sr.italic = True
    sr.font.name = "Georgia"
    sr.font.size = Pt(10.5)

    bp = doc.add_paragraph()
    br = bp.add_run(
        "DRAFT FOR QUALIFIED CANADIAN COUNSEL REVIEW — NOT FILED — NOT LEGAL ADVICE | "
        f"Generated: {GEN_DATE} | Reviewing Counsel: _______________________ | "
        "All [PENDING_PRIMARY_SOURCE] citations require local hashed artifact verification prior to reliance."
    )
    br.font.name = "Calibri"
    br.font.size = Pt(8.5)
    br.font.color.rgb = RGBColor(0x7A, 0x10, 0x10)

    for heading, paras in sections:
        hp = doc.add_heading(heading, level=1)
        for run in hp.runs:
            run.font.name = "Georgia"
            run.font.size = Pt(12)
            run.font.color.rgb = RGBColor(0x10, 0x24, 0x45)
        for p in paras:
            clean = p.replace("**", "").replace("`", "")
            if clean.startswith("- "):
                pp = doc.add_paragraph(clean[2:], style="List Bullet")
            elif clean.startswith("|"):
                pp = doc.add_paragraph(clean)
                for r in pp.runs:
                    r.font.name = "Consolas"
                    r.font.size = Pt(7.5)
                continue
            else:
                pp = doc.add_paragraph(clean)
            pp.paragraph_format.space_after = Pt(5)
            for r in pp.runs:
                r.font.name = "Georgia"
                r.font.size = Pt(9.5)

    doc.save(str(docx_path))

def main():
    docs = [
        # --- 01_Pleadings_and_Complaints ---
        (
            "01_Pleadings_and_Complaints/01_Draft_Federal_Court_Judicial_Review_Notice_Bill_C39_Section35_NLCA",
            "NOTICE OF APPLICATION — FEDERAL COURT (RULE 300) [DRAFT]",
            "Challenging Executive Orders, Designations, Regulations & Early Authorizations Under Bill C-39 (Building Canada Strong Act, 2026)",
            [
                ("1. Procedural Posture & Strategic Framing (Mikisew 2018 + s. 114 FCA Forum Compliant!)", [
                    "Docket No.: `[PLACEHOLDER — NOT FILED]`. **CRITICAL FORUM UPDATE PER `S.C. 2026, c. 36, s. 114–115` (`NUN-SRC-041`):** Section 114 of Bill C-39 amends *Federal Courts Act* **s. 28(1)(a)** to route judicial review of Governor in Council Orders under *Building Canada Act* **ss. 5(1)/(3)/(4)** (Projects of National Interest) and **ss. 8.2(1)/(3)/(4)** (Regions of National Interest) **DIRECTLY to the FEDERAL COURT OF APPEAL** (and `s. 115(1)` sweeps pending Federal Court applications upward!). File `s. 5`/`s. 8.2` OIC challenges in the **Federal Court of Appeal** (`s. 28(1)(a)`), and reserve Federal Court Trial Division (`s. 18.1`) strictly for subordinate ministerial/delegate decisions (`ss. 8.4`/`8.5`/`8.6`) pending counsel jurisdictional check (`s. 156` likewise sends `CER Act` ss. `186.1(1)`/`263.2(1)` orders to the FCA!).",
                    "CRITICAL PLEADING DISCIPLINE: Per *Mikisew Cree First Nation v. Canada (Governor General in Council)* (2018 SCC, neutral citation `[PENDING_PRIMARY_SOURCE]`), parliamentary enactment of legislation is shielded from a judicially enforceable duty to consult. Accordingly, this draft challenges **executive conduct** — Governor in Council Orders under `s. 8.2`/`s. 5`, `s. 8.3(1)`/`s. 8.4(3)` waivers, `s. 8.4(1)` authorization documents, `s. 8.5(1)` condition removals, and `s. 8.6` subdelegated decisions — alongside declaratory relief regarding *Honour of the Crown*, `s. 8.2(5)(a)` regional-assessment prerequisite (`NuPPAA`/NLCA), and `s. 35(3)` NLCA paramountcy. Full 18-point rebuttal matrix: `04_Motions_and_Briefs/06_Bill_C39_SC2026_c36_Exhaustive_Inuit_Defense_and_Rebuttal_Compendium.{md,docx}`."
                ]),
                ("2. Proposed Parties (Subject to Counsel Confirmation of Mandate)", [
                    "- **Applicant(s):** `[Named Inuit Treaty Organization / Designated Regional Inuit Association / Affected Hamlet(s) & Hunters and Trappers Organization(s) — client mandate required prior to naming]`.",
                    "- **Respondent(s):** Attorney General of Canada; Minister of Crown-Indigenous Relations and Northern Affairs; Governor in Council; `[Targeted Permitting Minister(s) / Proponent as Added Respondent under Rule 303]`."
                ]),
                ("3. Relief Sought", [
                    "- An Order in the nature of *certiorari* quashing `[specific Order in Council / Region of National Interest designation / Early Authorization]` affecting Inuit Nunangat lands, waters, or harvesting rights (`INU-VEC-0003`, `0004`, `0009`).",
                    "- A Declaration that applying compressed one-year review caps or pre-assessment early authorizations inside the Nunavut Settlement Area contravenes the *Nunavut Land Claims Agreement Act*, S.C. 1993, c. 29, Articles 11-12 (*NuPPAA*, S.C. 2013, c. 14), and s. 35(3) of the *Constitution Act, 1982* (`INU-VEC-0033`, `0034`, `0035`).",
                    "- A Declaration that the Respondent breached the *Honour of the Crown* and duty to consult and accommodate (*Haida Nation*, 2004 SCC 73; *Clyde River*, 2017 SCC 40) by failing to provide accessible, translated, community-paced, funded consultation prior to designation or early authorization (`INU-VEC-0039`, `0055`).",
                    "- A Declaration requiring harmonization consistent with s. 5 of the *United Nations Declaration on the Rights of Indigenous Peoples Act*, S.C. 2021, c. 14 (`INU-VEC-0043`), and the 2022 *Inuit Nunangat Policy* (`INU-VEC-0020`).",
                    "- An interlocutory injunction/stay pending determination (*RJR-MacDonald*) barring irreversible early physical works."
                ]),
                ("4. Factual & Legislative Matrix (Linked Corpus Vectors)", [
                    "- Bill C-39 (*Building Canada Strong Act*, 45-1): tabled Sept. 21, 2026; House 3rd reading Dec. 3, 2026 (169-153); Standing Senate Committee on Indigenous Peoples interim report *More Than a Checkbox* (Dec. 10, 2026) warning against compressed consultation; Senate passage Dec. 16, 2026 (58-21, Sen. Nancy Karetak-Lindell voting NO); Royal Assent Dec. 16, 2026 (`INU-VEC-0002`–`0010`; local artifact `NUN-SRC-007`).",
                    "- Precursor ratchet: Bill C-5 (*One Canadian Economy Act / Building Canada Act*, June 2025, `INU-VEC-0012`, `NUN-SRC-008`).",
                    "- Temporal collision: 106 days prior to target April 1, 2027 Nunavut Devolution transfer (`INU-VEC-0011`, `0014`, `NUN-SRC-034`) and 105 days prior to Baffinland CCAA stay expiry (`INU-VEC-0061`).",
                    "- Historical notice of cumulative harm: Giant Mine arsenic legacy ($4.38B remediation, `INU-VEC-0072`), DEW Line contamination (`INU-VEC-0097`), and Baffinland Phase 2 rejection (`INU-VEC-0062`)."
                ]),
                ("5. Statutory Grounds & Key Authorities", [
                    "- *Constitution Act, 1982*, s. 35(1) & (3); *Nunavut Land Claims Agreement Act*, S.C. 1993, c. 29 (paramountcy clause `[verify exact section text]`); *NuPPAA*, S.C. 2013, c. 14; *UNDA*, S.C. 2021, c. 14, s. 5.",
                    "- *Haida Nation v. B.C.*, 2004 SCC 73; *Clyde River (Hamlet) v. Petroleum Geo-Services Inc.*, 2017 SCC 40; *R. v. Sparrow*, [1990] 1 S.C.R. 1075; *Yahey v. B.C.*, 2021 BCSC 1287; *Ontario (AG) v. Restoule*, 2024 SCC 27."
                ]),
                ("6. Supporting Evidence & Counsel Pre-Filing Checklist", [
                    "- Affidavit(s) of affected Inuit hunters/Elders (prepared under *Delgamuukw* oral-history protocol, `INU-VEC-0216`).",
                    "- Certified copy of Bill C-39 Royal Assent Act + Order in Council being impugned (`[PENDING_PRIMARY_SOURCE]`).",
                    "- Senate APPA *More Than a Checkbox* Interim Report (`NUN-SRC-037` portal; full report PDF `[PENDING_CAPTURE]`).",
                    "- Verify standing, 30-day *Federal Courts Act* s. 18.1(2) filing window from trigger Order in Council, and Rule 300/303 service requirements."
                ]),
            ],
        ),
        (
            "01_Pleadings_and_Complaints/02_Draft_Statement_of_Claim_Crown_Fiduciary_Breach_and_Continuing_Wrongs",
            "STATEMENT OF CLAIM — CROWN FIDUCIARY BREACH & CONTINUING WRONGS [DRAFT]",
            "Consolidated Historical-to-Contemporary Constitutional, Fiduciary & Equitable Claim Framework (Inuit Nunangat / Nunavut)",
            [
                ("1. Nature of Action & Forum Options", [
                    "Docket No.: `[PLACEHOLDER — NOT FILED]`. Candidate Fora (counsel election required): Nunavut Court of Justice (NCJ) / Federal Court of Canada (note *Crown Liability and Proceedings Act*, R.S.C. 1985, c. C-50, and concurrent jurisdiction under *Federal Courts Act* s. 17).",
                    "This draft consolidates the **continuing-wrongs evidentiary continuum** (1870–2026) into structured causes of action designed for counsel narrowing, release-bar screening, and representative-plaintiff mandate confirmation."
                ]),
                ("2. Proposed Counts (For Counsel Triage & Severance)", [
                    "- **Count 1 — Declaratory Relief for Systemic Breaches of the Honour of the Crown** (*MMF*, 2013 SCC 14 — limitations-exempt declaratory pathway!): 1870 Rupert's Land Term 14 exclusion (`INU-VEC-0123`), 1880 Arctic Archipelago unilateral annexation (`INU-VEC-0124`), 1912 Quebec Boundaries title-surrender failure (`INU-VEC-0126`), 1924 *Indian Act* ambiguity (`INU-VEC-0131`), 1939 *Re Eskimos* exclusion of Inuit parties (`INU-VEC-0132`).",
                    "- **Count 2 — Breach of Fiduciary Duty & Equitable Damages** (*Guerin*, [1984] 2 S.C.R. 335; *Restoule*, 2024 SCC 27): Uncompensated exploitation, resource-benefit shortfalls, and failure to protect Inuit interests post-*Re Eskimos* (1939) through contemporary implementation gaps (subject to NLCA Art. 2.7.1 & NTI 2015 release screening!).",
                    "- **Count 3 — Unlawful / Negligent Forced Displacement & Destruction of Subsistence Capital** (Non-released subclasses ONLY): 1953-1955 High Arctic Relocations (`INU-VEC-0001`, `0091`), 1957-1958 Garry Lake famine response (`INU-VEC-0107`), qimmiit killings (`INU-VEC-0092`, `0093`), 1941-1970 E-number disc dehumanization (`INU-VEC-0096`), and C.D. Howe TB separations/unmarked burials (`INU-VEC-0094`, `0095`).",
                    "- **Count 4 — Environmental Remediation, Toxic Legacy & Cumulative Treaty Infringement** (*Yahey*, 2021 BCSC 1287): DEW Line/Cold War contamination (`INU-VEC-0097`–`0099`), orphaned mining legacies (`INU-VEC-0068`, `0072`, `0075`), and cumulative permitting threats under Bill C-39 (`INU-VEC-0002`–`0011`).",
                    "- **Count 5 — Repudiation of Doctrine of Discovery / Underlying-Title Clarification** (Declaratory): Anchored in 1537 *Sublimis Deus*, *Calder* (1973), *Baker Lake* (1980), *Tsilhqot'in* (2014), TRC Calls #45/#47-49, UNDA (2021), and the Vatican Joint Statement of March 30, 2023 (`INU-VEC-0017`, `0181`–`0187`).",
                    "- **Count 6 — Unjust Enrichment / Constructive Trust & Accounting**: Ordering forensic accounting of historic unconsented extraction and federal/corporate subsidy flows (`INU-VEC-0221`, `0225`). Damages: `UNQUANTIFIED_PENDING_FORENSIC_ACCOUNTING`."
                ]),
                ("3. Mandatory Pre-Filing Release-Bar Audit", [
                    "Counsel MUST audit and carve out any claims released under: (a) NLCA Art. 2.7.1 (1993, `INU-VEC-0033`); (b) *NTI v. Canada* Settlement (May 4, 2015, `INU-VEC-0038`); (c) IRSSA (2006/2007, `INU-VEC-0047`); (d) *McLean* Federal Day Schools Settlement (2019, `INU-VEC-0051`); (e) Sixties Scoop Settlement (2018, `INU-VEC-0101`); (f) 2010/2019/2024 apology-linked funding MOUs (`INU-VEC-0015`, `0036`, `0050`)."
                ]),
                ("4. Relief Sought", [
                    "Declaratory relief across Counts 1-5; equitable accounting; remediation trust establishment for unremediated Arctic sites; non-released subclass compensation (`UNQUANTIFIED_PENDING_FORENSIC_ACCOUNTING`); repatriation/archival access order covering LAC, HBCA, NCTR, and medical records; pre-/post-judgment interest and solicitor-and-client costs."
                ]),
            ],
        ),
        (
            "01_Pleadings_and_Complaints/03_Draft_Statement_of_Claim_Metis_Inuit_Joint_Historical_Dispossession",
            "COMPANION STATEMENT OF CLAIM — MÉTIS-INUIT HISTORICAL DISPOSSESSION NEXUS [DRAFT]",
            "Coordinated Framework Linking HBC 1670 Charter, 1869-70 Deed of Surrender, Manitoba Act s. 31-32, Scrip Fraud & s. 91(24) Parity",
            [
                ("1. Cross-Repository Coordination Mandate", [
                    "Prepared for joint counsel review alongside sister repository `turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation`. Preserves distinct legal identities of **Inuit** and **Métis** peoples under s. 35(2) of the *Constitution Act, 1982* — zero conflation of distinct Indigenous rights or overlapping territorial claims!"
                ]),
                ("2. Shared Constitutional & Corporate Spine", [
                    "- **1605-1610 → 1740s-1783 Métis Ethnogenesis & Contact Spine:** Port-Royal (1605), Québec (1608), Étienne Brûlé (1610, `INU-VEC-0189`), Great Lakes Métis (`INU-VEC-0194`, *Powley* 2003 SCC 43), NWC (1779/1783, `INU-VEC-0198`), Alexander Mackenzie Dehcho-Arctic link (1789, `INU-VEC-0199`).",
                    "- **1670 → 1869-70 → 2025 HBC Corporate Dispossession Spine:** May 2, 1670 Royal Charter (`INU-VEC-0190`), 1811 Selkirk Concession & 1816 Seven Oaks (`INU-VEC-0151`–`0153`), 1821 Merger & 1849 *Sayer* (`INU-VEC-0154`), 1869-70 Deed of Surrender (£300,000 + ~7M acres, `INU-VEC-0122`), March 7, 2025 CCAA & $18M Weston/Thomson Charter auction (`INU-VEC-0063`), and 1987 Northern Stores → North West Company Inc. retail lineage (`INU-VEC-0078`).",
                    "- **1870 → 1885 → 2013/2016 Constitutional & Scrip Breach Spine:** *Manitoba Act, 1870* ss. 31-32 (`INU-VEC-0155`), Scrip Commissions speculator fraud (`INU-VEC-0157`), 1885 Batoche / CPR bailout / Louis Riel (`INU-VEC-0158`), Road Allowance diaspora (`INU-VEC-0160`), 1930 NRTAs (`INU-VEC-0133`), 1938 Alberta Métis Settlements (`INU-VEC-0134`), *MMF* (2013 SCC 14, `INU-VEC-0058`), and **s. 91(24) parity**: *Re Eskimos* [1939] (Inuit) ↔ *Daniels* 2016 (Métis) (`INU-VEC-0060`, `0132`)."
                ]),
                ("3. Key Doctrinal Questions for Joint Counsel", [
                    "- Avoiding Bill C-53-style overlapping-rights friction with First Nations (`INU-VEC-0016`).",
                    "- Leveraging *MMF* (2013 SCC 14) declaratory pathway + *Restoule* (2024 SCC 27) Honour-of-the-Crown damages principles for unredressed scrip/Manitoba Act breaches.",
                    "- Accounting discovery over LAC RG15 scrip affidavits and HBCA 1670-2025 ledgers (`INU-VEC-0157`, `0221`)."
                ]),
            ],
        ),
        (
            "01_Pleadings_and_Complaints/04_Draft_Intervener_Factum_Outline_Baffinland_CCAA_Environmental_and_Inuit_Rights",
            "DRAFT INTERVENER FACTUM / MOTION OUTLINE — BAFFINLAND CCAA PROCEEDINGS",
            "Ontario Superior Court of Justice (Commercial List) — Environmental Reclamation & Inuit IIBA Protections",
            [
                ("1. Proceeding Reference", [
                    "Proceeding: *In re Nunavut Iron Ore, Inc., Baffinland Iron Mines Corporation et al.* (CCAA Initial Order May 15, 2026; Monitor: FTI Consulting Canada Inc.; stay extended to March 31, 2027) — **exact ONSC court file number `[PENDING_PRIMARY_SOURCE]`** (`INU-VEC-0061`; Monitor URL `NUN-SRC-035`).",
                    "Stakeholder Alignment: Draft template strictly for authorized counsel representing Qikiqtani Inuit Association (QIA), NTI, or affected North Baffin Hamlets."
                ]),
                ("2. Core Legal Submission — Redwater Energy (2019 SCC 5)", [
                    "Under *Orphan Well Association v. Grant Thornton Ltd.*, 2019 SCC 5 (`INU-VEC-0076`), statutory end-of-life environmental abandonment and reclamation obligations are NOT provable monetary 'claims' compromiseable in insolvency. Any Sale and Investment Solicitation Process (SISP), vesting order, or credit bid led by First Secured Lenders (Oaktree Capital Management, Hartree Partners), DIP Lender (Export Development Canada), or equity holders (ArcelorMittal, EMG, NIO) MUST satisfy full Mary River Mine & Milne Port reclamation bonding obligations **ahead of secured recoveries**."
                ]),
                ("3. Inuit Impact Benefit Agreement (IIBA) & Marine-Mammal Protections", [
                    "- Bar any 'free-and-clear' vesting order stripping IIBA royalty, employment, or wildlife-monitoring covenants or legacy NIRB/NWB licence conditions.",
                    "- Prevent unapproved Phase 2 Milne Inlet railway liabilities (rejected Nov. 2022, `INU-VEC-0062`) from diluting reclamation reserves or forcing re-litigation under Bill C-39 fast-track pressure.",
                    "- Require full notice & consultation with QIA, NTI, and North Baffin Hamlets ahead of the March 31, 2027 stay expiry / April 1, 2027 Devolution milestone."
                ]),
                ("4. Relief Requested", [
                    "Intervention/interested-party status; mandatory environmental-security priority clause in any Approval and Vesting Order; full production of audited reclamation-cost estimates and DIP terms; express preservation of NLCA/NIRB/NWB regulatory jurisdiction."
                ]),
            ],
        ),
        (
            "01_Pleadings_and_Complaints/05_Draft_Class_Action_Certification_Motion_Framework",
            "CLASS ACTION CERTIFICATION FRAMEWORK (FEDERAL COURT RULE 334.16) [DRAFT]",
            "Common Issues, Subclass Architecture & Limitations Strategy for Non-Released Inuit/Arctic Subclasses",
            [
                ("1. Rule 334.16(1) Five-Part Certification Matrix", [
                    "| Criterion | Proposed Framing | Key Risks / Counsel Verification |",
                    "| :--- | :--- | :--- |",
                    "| (a) Reasonable Cause of Action | Fiduciary breach, Honour of the Crown, negligence, unjust enrichment, s. 35/Charter | Avoid legislative-process duty to consult (*Mikisew* 2018); check statutory bars |",
                    "| (b) Identifiable Class | Non-released subclasses: (i) High Arctic relocatees/descendants, (ii) E-number/TB evacuee families, (iii) uncompensated qimmiit/non-QTC/non-Nunavik regions, (iv) contaminated-site-adjacent communities | Exclude already-released IRSSA/*McLean*/2015 NTI/2024 Nunavik claims! |",
                    "| (c) Common Issues | Did Canada owe systemic s. 91(24)/fiduciary duties? Did policies breach standard? Are punitive/declaratory remedies appropriate? | Ensure individual trauma causation stays at Stage 2 |",
                    "| (d) Preferable Procedure | Class proceeding vs. individual suits across remote fly-in Arctic hamlets | Strong access-to-justice factor given geographic/cost barriers |",
                    "| (e) Representative Plaintiff | Named representative(s) with litigation plan & no conflicts | Pending client retention & community council endorsement |",
                ]),
                ("2. Subclass Exclusions & Parallel Class Actions", [
                    "Mandatory conflict check against existing/settled proceedings: *McLean* Federal Day Schools (2019), IRSSA (2006), Sixties Scoop (2018), Indian Hospitals class action (`[PENDING_PRIMARY_SOURCE]` status check for Inuit!), and Nutrition North Canada proposed class action (`INU-VEC-0078`)."
                ]),
            ],
        ),

        # --- 02_Discovery_and_Evidentiary ---
        (
            "02_Discovery_and_Evidentiary/01_Master_ATIP_FOIA_and_Archival_Production_Plan",
            "MASTER ATIP, FOIA & ARCHIVAL PRODUCTION PLAN [DRAFT]",
            "Targeted Legal Record Requests Across 8 Archival Families (Canada, UK, Vatican, US)",
            [
                ("1. Canadian Federal ATIP Targets (Access to Information Act, R.S.C. 1985, c. A-1)", [
                    "- **Privy Council Office (PCO) & Justice Canada:** Non-privileged background policy memos, economic analyses, and s. 35/UNDA consistency reviews relating to Bill C-39 (45-1, `INU-VEC-0002`–`0011`) and Bill C-5 (45-1, `INU-VEC-0012`) — expect s. 21/23/39 Cabinet-confidence exemptions; request severability under s. 25.",
                    "- **CIRNAC / ISC:** Executed Nunavut Devolution Agreement (Jan. 18, 2024) royalty annexes; 2019 Qikiqtani MOU; 2024 Nunavik $45M settlement; Nutrition North Canada per-retailer subsidy ledgers (`INU-VEC-0078`); Nunavut FCSI site inventory (`INU-VEC-0075`).",
                    "- **Export Development Canada (EDC):** Non-exempt financing disclosures & environmental/human-rights screening tied to Baffinland Iron Mines DIP financing (`INU-VEC-0061`, `0225`).",
                    "- **DND / NORAD:** DEW Line remediation completion certificates, PCB/PFAS monitoring reports, NWS contractor environmental audits, Nanisivik Naval Facility assessments (`INU-VEC-0070`, `0097`–`0099`).",
                    "- **Library and Archives Canada (LAC):** RG10 (Indian Affairs Pass System & Davin), RG15 (Métis Half-Breed Scrip affidavits/ledgers), RG22/RG85 (Northern Affairs 1953-55 High Arctic, 1957-58 Garry Lake, E-number disc registries, qimmiit directives), RG29 (CGS C.D. Howe TB evacuations & sanatoria burial logs)."
                ]),
                ("2. International & Foreign Sovereign Repositories", [
                    "- **UK National Archives (Kew — FOI Act 2000):** Colonial Office & Privy Council files re: 1868 *Rupert's Land Act*, 1869-70 Deed of Surrender, 1880 *Adjacent Territories Order*, 1769 Moravian 100,000-acre Labrador grant, 1496/1577 patents.",
                    "- **US NARA (FOIA, 5 U.S.C. § 552):** USAF / DoD records on Crystal II (Frobisher Bay, 1942), DEW Line construction/hazmat disposal, Resolute Bay Joint Arctic Weather Station.",
                    "- **Vatican Apostolic Archive:** Certified archival extracts re: 1452 *Dum Diversas*, 1455 *Romanus Pontifex*, 1493 *Inter caetera*, 1537 *Sublimis Deus*, and Oblate correspondence (subject to Vatican access rules)."
                ]),
                ("3. Key Search Terms & E-Number Rule", [
                    "ALWAYS pair Inuit family names with historical **E-/W-number disc identifiers** (1941-1970) and historic syllabic/orthographic variants (e.g., Port Harrison = Inukjuak; Frobisher Bay = Iqaluit; Cape Dorset = Kinngait; Coppermine = Kugluktuk; Spence Bay = Taloyoak)."
                ]),
            ],
        ),
        (
            "02_Discovery_and_Evidentiary/02_Corporate_and_Institutional_Subpoena_Schedule",
            "NON-PARTY PRODUCTION & SUBPOENA TARGET SCHEDULE [DRAFT]",
            "Corporate, Financial, Insolvency & Ecclesiastical Custodians (Rule 233 / Provincial Rule 30.10 Equivalent)",
            [
                ("1. Extractive, Logistics & Financial Entities", [
                    "- **Baffinland Iron Mines / Nunavut Iron Ore / ArcelorMittal / EMG / Oaktree / Hartree / FTI Consulting:** Phase 2 capex records, reclamation-bonding calculations, DIP terms, marine-mammal monitoring, IIBA payments (`INU-VEC-0061`, `0062`).",
                    "- **Agnico Eagle Mines / B2Gold / MMG Ltd. / Orano Canada / De Beers / Glencore / Vale / Teck:** ESTMA reconciliations, caribou/tailings studies, closure-cost updates, lobbyist registrations relating to Bills C-5 & C-39 (`INU-VEC-0064`–`0071`).",
                    "- **The North West Company Inc. (Northern / NorthMart):** Nutrition North subsidy pass-through spreadsheets, supplier rebates, Arctic freight invoices (`INU-VEC-0078`).",
                    "- **Hudson's Bay Company Archives (Archives of Manitoba) & 2025 HBC CCAA Monitor (Alvarez & Marsal):** 1670-1870 dividend ledgers, 1869-70 7M-acre land-sale accounts, 1920s Arctic fox-fur pricing, 1987 Northern Stores divestiture, 2025 Charter auction orders (`INU-VEC-0063`, `0122`, `0130`, `0221`).",
                    "- **Chartered Banks (BMO, RBC, CIBC, Scotiabank, TD):** Historic records (if extant) re: Métis scrip buyout credit lines, CPR 1885 syndicate financing, and modern Arctic project syndications (`INU-VEC-0074`, `0157`, `0158`)."
                ]),
                ("2. Ecclesiastical & Archival Institutions", [
                    "- **Oblates of Mary Immaculate (OMI), Grey Nuns (Sisters of Charity of Montreal), Anglican Church of Canada (Diocese of the Arctic), Moravian Church:** Sacramental, baptismal, burial, residential/hostel staffing, and federal-grant accounting ledgers (`INU-VEC-0102`, `0103`, `0106`, `0195`)."
                ]),
            ],
        ),
        (
            "02_Discovery_and_Evidentiary/03_ESI_Custodial_Preservation_and_Anti_Spoliation_Notice_Draft",
            "NOTICE OF PRESERVATION & LITIGATION HOLD DEMAND [DRAFT]",
            "Anti-Spoliation Notice to Crown & Corporate Custodians (Not Sent — Counsel Approval Required)",
            [
                ("1. Purpose & Scope", [
                    "Formal preservation-demand template putting named federal, territorial, corporate, insolvency-monitor, and institutional custodians on notice to suspend routine auto-deletion and preserve ESI/paper records relevant to anticipated litigation — **only send upon direct authorization of retained counsel**."
                ]),
                ("2. Categories Subject to Preservation", [
                    "- All Bill C-39 (45-1) & Bill C-5 (45-1) consultation logs, draft Orders in Council, Regions of National Interest maps, and IAAC/DFO/ECCC/CER communications (2024–present).",
                    "- All Nunavut Devolution transition drafts & federal carve-out analyses (2020–present).",
                    "- All Baffinland CCAA SISP bids, closure-cost estimates, EDC DIP agreements, and environmental monitoring logs (2018–present).",
                    "- All historical HBC/Northern Stores/Nutrition North, church hostel, TB sanatorium, and DEW Line/contaminated-site records (native electronic formats + metadata)."
                ]),
                ("3. Forensic Integrity Standards", [
                    "Preserve in native format with intact metadata, chain-of-custody logs, and SHA-256 checksum manifests; note spoliation inference doctrines (*St. Louis v. Canada*, SCC `[verify cite before sending]`) under Canadian civil-evidence law."
                ]),
            ],
        ),

        # --- 04_Motions_and_Briefs ---
        (
            "04_Motions_and_Briefs/01_Legal_Memo_Bill_C39_2026_Constitutional_and_Treaty_Analysis",
            "MEMORANDUM OF LAW — BILL C-39 (2026) CONSTITUTIONAL, TREATY & STATUTORY ANALYSIS [DRAFT]",
            "Comparing Bill C-39 (2026) vs. Bill C-5 (2025), Bill C-39 (1998), NLCA (1993), NuPPAA (2013), UNDA (2021) & Devolution (2024)",
            [
                ("1. Issue Presented & Disclaimer", [
                    "**Canadian Law Only** (US statutory canons expressly excluded per workspace `legal-statutory-analysis` boundary). Draft memorandum for qualified Canadian constitutional/Aboriginal-law counsel. Every statutory reference pending consolidated Royal Assent PDF is marked `[PENDING_PRIMARY_SOURCE]`."
                ]),
                ("2. Double Bill C-39 Architectural Comparison", [
                    "| Dimension | Bill C-39 (36-1, 1998) — `S.C. 1998, c. 15` | Bill C-39 (45-1, 2026) — *Building Canada Strong Act* |",
                    "| :--- | :--- | :--- |",
                    "| Royal Assent | June 11, 1998 | Dec. 16, 2026 |",
                    "| Core Purpose | Prepare Nunavut creation; grant Senate & House seats (*Constitution Act, 1999 (Nunavut)*) | Accelerate major resource/infrastructure projects; ~20-act omnibus |",
                    "| Nunavut Impact | Created Nunavut's Senate seat (now Sen. Nancy Karetak-Lindell) | Sen. Karetak-Lindell voted NO (58-21) citing Giant Mine legacy |",
                    "| Consultation Risk | Implemented prior negotiated 1993 NLCA | Enacted unamended 6 days after APPA *More Than a Checkbox* warning |",
                ]),
                ("3. Key Constitutional & Modern-Treaty Tension Points", [
                    "- **NLCA Paramountcy (`S.C. 1993, c. 29`):** Section 35(3) constitutionalizes NLCA co-management (NPC/NIRB/NWB/NWMB). Any Bill C-39 'Region of National Interest' order overriding NLCA Art. 11/12 triggers direct constitutional infringement requiring strict *Sparrow* justification.",
                    "- **Clyde River Floor (2017 SCC 40):** A rigid 1-year timeline **cannot** compress Crown/tribunal duty to consult below the constitutional floor of accessible, meaningful, translated, funded consultation.",
                    "- **Early Authorizations = Sunk-Cost Coercion:** Authorizing physical works before EA/consultation completes creates irreversible momentum (*fait accompli*) — squarely conflicting with *Haida Nation* (good-faith meaningful consideration *before* decision!).",
                    "- **UNDA s. 5 Consistency Mandate (`S.C. 2021, c. 14`):** Statutory inconsistency argument (remedial/interpretive presumption that Parliament intends compliance with its own 2021 statute unless expressly displaced).",
                    "- **Pre-Devolution Timing:** Enacted 106 days before April 1, 2027 Nunavut Devolution target — risks hollowing out transferred Crown-land authority."
                ]),
                ("4. Litigation Posture Conclusion (Confidence Bands)", [
                    "- **High Confidence:** Attacking *Parliament's enactment* for failure to consult faces the *Mikisew Cree* (2018) bar. Focus strictly on *executive orders, designations, regulations & project authorizations*.",
                    "- **High Confidence:** Concrete Nunavut project approvals bypassing NLCA/NIRB trigger strong s. 35(3) & *Clyde River* review grounds.",
                    "- **Medium Confidence:** UNDA s. 5 & 2022 *Inuit Nunangat Policy* serve as powerful interpretive/bad-faith context rather than standalone veto causes of action.",
                    "- **Low/Open (Requires Royal Assent Text):** Division-of-powers, severance, and exact statutory-override language across the ~20 amended acts pending PDF capture."
                ]),
            ],
        ),
        (
            "04_Motions_and_Briefs/02_Legal_Memo_Limitations_Immunity_Crown_Liability_and_Continuing_Wrongs",
            "MEMORANDUM OF LAW — LIMITATIONS, CROWN IMMUNITY & CONTINUING WRONGS [DRAFT]",
            "Neutralizing Procedural Threshold Defenses in Historical & Ongoing Colonial-Breach Claims",
            [
                ("1. Limitations Defenses & How MMF (2013 SCC 14) Bypasses Them", [
                    "Canada routinely pleads provincial/territorial limitation statutes (typically 2-year discoverability / 15-30-year ultimate caps) and *Crown Liability and Proceedings Act* s. 32. **Four key rebuttals** require counsel calibration per forum:",
                    "- **Declaratory Relief Immunity (*MMF*, 2013 SCC 14):** Constitutional declarations remedying systemic breaches of the Honour of the Crown are **NOT barred by limitations**!",
                    "- **Continuing Wrong / Continuing Breach:** Unremediated toxics (DEW Line, Giant Mine), ongoing unfulfilled NLCA/devolution duties, and Bill C-39 fast-track applications constitute *continuing* breaches (compare ARSIWA Art. 14(2) internationally!).",
                    "- **Discoverability & Concealment / Fraudulent Concealment:** Victims lacking translated archival access (E-number/RG85/RG15 records held exclusively by Crown/churches!) could not discover internal directives until commission disclosures (QTC 2010-2013, TRC 2015, ATIP).",
                    "- **Statutory Exceptions for Institutional/Sexual Abuse:** Most Canadian provinces/territories abolished limitations periods for sexual/physical assault claims involving dependency/trust — check Nunavut *Limitation of Actions Act* amendments!"
                ]),
                ("2. Crown Immunity, Act of State & Intertemporal Law", [
                    "- *Crown Liability and Proceedings Act*, R.S.C. 1985, c. C-50: waives historic immunity for torts/contracts within statutory limits; note *Hinse v. Canada* / *Elder Advocates* standards for *Crown bad faith* and *fiduciary duty*.",
                    "- **Act of State / High Policy:** Cannot extinguish domestic s. 35 constitutional rights (*Sparrow*, *Haida*, *MMF*, *Restoule*)!",
                    "- **Doctrine of Discovery / Intertemporal Law:** 1537 *Sublimis Deus* and 1763 Royal Proclamation rebut 'standards of the day' defenses; 2023 Vatican repudiation removes ecclesiastical legitimacy."
                ]),
            ],
        ),
        (
            "04_Motions_and_Briefs/03_Draft_Motion_for_Interlocutory_Injunction_RJR_MacDonald",
            "DRAFT INTERLOCUTORY INJUNCTION BRIEF — RJR-MACDONALD THREE-PART TEST",
            "Template Motion to Stay Bill C-39 Early Authorizations / Region of National Interest Works Pending Judicial Review",
            [
                ("1. Legal Standard — RJR-MacDonald Inc. v. Canada (AG), [1994] 1 S.C.R. 311", [
                    "Cite `[PENDING_PRIMARY_SOURCE]` check of exact SCC reporter page before filing. Movant must establish: (1) **serious issue to be tried** (low threshold unless final-resolution exception); (2) **irreparable harm** not compensable in money; and (3) **balance of convenience** favoring the stay."
                ]),
                ("2. Application to Bill C-39 Arctic Early Authorizations", [
                    "- **Serious Issue:** Arguable breach of NLCA Art. 11-12 paramountcy, *Clyde River* consultation floor, *Yahey* cumulative impacts, and *UNDA* s. 5.",
                    "- **Irreparable Harm:** Early road/rail/port blasting, ice-breaking, or drilling across caribou calving grounds or narwhal migration waters (*Eclipse Sound*) cannot be undone by post-hoc cash damages — plus cultural/subsistence loss to Inuit harvesting economy is inherently non-monetizable.",
                    "- **Balance of Convenience & Public Interest:** Preserving the *status quo* during a focused judicial review prevents another *Giant Mine* ($4.38B!) or *Baffinland Phase 2* ($1.4B sunk pre-approval debt!) disaster. Public interest favors constitutional compliance over irreversible premature construction."
                ]),
            ],
        ),
        (
            "04_Motions_and_Briefs/04_Legal_Memo_Cumulative_Impacts_Yahey_and_Clyde_River",
            "MEMORANDUM OF LAW — CUMULATIVE IMPACTS UNDER YAHEY & CLYDE RIVER [DRAFT]",
            "Aggregating Multi-Era Industrial, Military, Shipping & Climate Stressors Across Inuit Nunangat",
            [
                ("1. Core Thesis", [
                    "Bill C-39 evaluates projects one by one inside a compressed 12-month clock. Under *Yahey v. British Columbia*, 2021 BCSC 1287 (`INU-VEC-0077`), and *Clyde River*, 2017 SCC 40 (`INU-VEC-0039`), courts must assess whether the **cumulative** burden across time and sectors pushes treaty-protected harvesting and culture past the constitutional tipping point."
                ]),
                ("2. Inuit Nunangat Cumulative Stressor Ledger", [
                    "Historical baseline: 1820s-1910s whaling collapse (`0161`) → 1950s qimmiit/relocation shock (`0001`, `0092`) → DEW Line/NWS PCB & PFAS contamination (`0097`, `0099`) → North Rankin/Nanisivik/Polaris/Jericho/Giant Mine legacies (`0068`–`0072`) → active Agnico Eagle/B2Gold/Baffinland ice-breaking shipping & roads (`0061`, `0064`, `0065`) → proposed Grays Bay/Izok corridor (`0066`) → climate-accelerated sea-ice loss (`0081`) → **Bill C-39 accelerated industrial layer (`0002`–`0009`)**!"
                ]),
                ("3. Strategic Value & Limitations", [
                    "Note *Yahey* is a **B.C. Supreme Court** trial ruling (persuasive, not binding in Nunavut/Federal Court) involving a historic Treaty 8 context. Counsel must adapt carefully to NLCA Art. 5 (wildlife) & Art. 12 (impact review) text and supplement with Inuit Qaujimajatuqangit baseline evidence."
                ]),
            ],
        ),
        (
            "04_Motions_and_Briefs/05_Claim_Elements_and_Proof_Chart",
            "ELEMENT-BY-ELEMENT CLAIM & PROOF CHART [DRAFT]",
            "Pin-Cited Mapping of Causes of Action to Corpus Vectors & Gap Detection (legal-claim-chart standard)",
            [
                ("1. Cause-of-Action Proof Matrix", [
                    "| Claim / Theory | Required Element | Mapped Vector IDs | Current Proof Status | Gap / Action Required |",
                    "| :--- | :--- | :--- | :--- | :--- |",
                    "| JR: Duty to Consult (*Haida*/*Clyde River*) | Crown conduct contemplated (non-legislative!) | `INU-VEC-0003`, `0004`, `0009`, `0039` | `SCAFFOLD` | Wait for / attach specific OIC or early permit |",
                    "| JR: NLCA Paramountcy | Treaty right conflicts with compressed permit | `INU-VEC-0033`, `0034`, `0035` | `PENDING_PRIMARY_SOURCE` | Capture consolidated NLCA & S.C. 1993 c. 29 PDFs |",
                    "| Declaration: Honour of the Crown (*MMF*) | Constitutional promise + persistent non-fulfillment | `INU-VEC-0058`, `0123`, `0126`, `0155` | `CITATION_CONFIRMED` | Pull LAC RG15/RG85 & 1870/1912 PDFs |",
                    "| Fiduciary Duty (*Guerin*/*Restoule*) | Cognizable Indigenous interest + Crown discretion | `INU-VEC-0019`, `0053`, `0132`, `0038` | `PENDING_PRIMARY_SOURCE` | Screen 2015 NTI & 1993 Art. 2.7.1 releases |",
                    "| CCAA Environmental Priority (*Redwater*) | Regulatory closure/reclamation obligation | `INU-VEC-0061`, `0072`, `0076` | `PUBLIC_CAPTURE_PENDING` | Pull FTI Monitor reports & NWB water licenses |",
                    "| Cumulative Impacts (*Yahey*) | Aggregate erosion of meaningful harvesting | `INU-VEC-0064`–`0077`, `0097`–`0099` | `PENDING_PRIMARY_SOURCE` | Commission GIS cumulative-footprint expert report |",
                    "| UN CERD EWUAP | Imminent discriminatory risk to Indigenous lands | `INU-VEC-0002`, `0008`, `0010`, `0212` | `PARTIAL_CAPTURE` | Obtain Indigenous co-submitter mandates + Bill C-39 PDF |",
                ]),
            ],
        ),

        # --- 05_International_Tribunals ---
        (
            "05_International_Tribunals/01_Draft_UN_CERD_Early_Warning_Urgent_Action_Submission",
            "SUBMISSION TO UN CERD — EARLY WARNING & URGENT ACTION PROCEDURE [DRAFT]",
            "Concerning Canada's Bill C-39 (Building Canada Strong Act, Dec. 16, 2026) & Arctic Extractive Fast-Tracking",
            [
                ("1. Forum & Mandate", [
                    "Body: UN Committee on the Elimination of Racial Discrimination (CERD), Early Warning and Urgent Action Procedure (EWUAP). Treaty: ICERD (ratified by Canada Oct. 14, 1970, `INU-VEC-0212`), specifically **Art. 5** and **General Recommendation XXIII (1997)** (informed consent over Indigenous lands/resources). **Note:** EWUAP does not require domestic-remedy exhaustion!"
                ]),
                ("2. Urgent Factual Trigger", [
                    "On December 16, 2026, Canada enacted Bill C-39 (*Building Canada Strong Act*) unamended — **6 days** after its own Senate Indigenous Peoples Committee warned (*More Than a Checkbox*, Dec. 10, 2026) against reducing consultation to a formality, and over unified opposition from AFN, UBCIC, NAN, MNO, and Nunavut Senator Nancy Karetak-Lindell (`INU-VEC-0002`–`0010`). Enactment precedes target April 1, 2027 Nunavut Devolution by 106 days (`INU-VEC-0011`)."
                ]),
                ("3. Requested Urgent Committee Actions", [
                    "- Transmit urgent letter of inquiry to Canada requesting pause on any 'Region of National Interest' designation or early-works authorization affecting Indigenous territories without verified FPIC.",
                    "- Request Canada explain reconciliation of Bill C-39 & Bill C-5 with *UNDA* (2021), *Inuit Nunangat Policy* (2022), and *MMIWG* Calls for Justice 13.1-13.5.",
                    "- Track remediation transparency for DEW Line, Giant Mine, and Baffinland CCAA closure obligations."
                ]),
            ],
        ),
        (
            "05_International_Tribunals/02_Draft_IACHR_Petition_Outline_American_Declaration",
            "PETITION OUTLINE — INTER-AMERICAN COMMISSION ON HUMAN RIGHTS (IACHR) [DRAFT]",
            "Under the American Declaration of the Rights and Duties of Man (1948) & ADRIP (2016) — Note: Canada Not Party to ACHR",
            [
                ("1. Jurisdictional Precision", [
                    "Canada is an OAS member subject to the **American Declaration** and IACHR petition/precautionary-measures competence (previously invoked by Inuit in the **2005 ICC Climate Change Petition**, `INU-VEC-0081`!). Canada has **NOT** ratified the American Convention (ACHR) or Inter-American Court jurisdiction (`INU-VEC-0213`)."
                ]),
                ("2. Potential Articles Invoked", [
                    "Articles I (life/security), III (culture/spirituality), VII (children), VIII (residence/movement), XI (health/environment), XIII (culture), XXIII (property/ancestral lands), and XVIII (fair trial/effective remedy) — read alongside ADRIP (2016) and ARSIWA Art. 14 continuing wrongs (`INU-VEC-0214`)."
                ]),
                ("3. Exhaustion & Precautionary-Measures Gate", [
                    "Counsel must document domestic exhaustion OR Art. 31(2) exceptions (unwarranted delay, unavailable effective remedy against *Mikisew 2018* parliamentary shield). Request **Art. 25 Precautionary Measures** only upon concrete, imminent, irreparable project threat."
                ]),
            ],
        ),
        (
            "05_International_Tribunals/03_Draft_UN_Special_Rapporteur_Indigenous_Peoples_Communication",
            "JOINT COMMUNICATION — UN SPECIAL RAPPORTEUR ON THE RIGHTS OF INDIGENOUS PEOPLES [DRAFT]",
            "Urgent Appeal & Thematic Allegation Letter — Bill C-39, Extractive Legacies & Historical Colonial Continuum",
            [
                ("1. Mandate & Co-Addressees", [
                    "Special Rapporteur on the Rights of Indigenous Peoples (lead); Special Rapporteur on Toxics and Human Rights (Giant Mine / DEW Line / Arctic sites); Working Group on Business and Human Rights (ArcelorMittal / Baffinland / Agnico Eagle / B2Gold / MMG / Orano / EDC)."
                ]),
                ("2. Core Requests", [
                    "Transmit joint allegation/urgent appeal letters to Canada regarding Bill C-39's 2026 collision with UNDA/UNDRIP Arts. 19 & 32(2), and to listed corporate actors under the UN Guiding Principles on Business and Human Rights (UNGPs)."
                ]),
            ],
        ),
        (
            "05_International_Tribunals/04_Draft_ICCPR_ICESCR_Human_Rights_Committee_Shadow_Report",
            "TREATY-BODY SHADOW REPORT — ICCPR & ICESCR PERIODIC REVIEW [DRAFT]",
            "Addressing Self-Determination, Inuit Subsistence, Housing, Food Security & Colonial Remedies",
            [
                ("1. Covenant Hooks (Acceded May 19, 1976 — INU-VEC-0211)", [
                    "- **Common Art. 1 (Self-Determination & Natural Wealth):** Colonial annexation without consent (1870/1880), partial NLCA extinguishment pressure, Bill C-39 override vs. April 2027 Devolution.",
                    "- **ICCPR Art. 27 (Minority/Indigenous Culture):** Qimmiit destruction, E-numbers, residential/day schools, language erosion, marine/caribou threats from fast-tracked mining.",
                    "- **ICESCR Art. 11 (Housing & Food):** Overcrowded Arctic housing deficit (`INU-VEC-0100`), Nutrition North monopoly/North West Company pass-through concerns (`INU-VEC-0078`).",
                    "- **ICESCR Art. 12 (Health):** TB/C.D. Howe legacy, Nanilavut unmarked graves, contaminated DEW Line/mine exposure (`INU-VEC-0072`, `0094`, `0097`)."
                ]),
            ],
        ),

        # --- 07_Strategic_Doctrines_and_Red_Team ---
        (
            "07_Strategic_Doctrines_and_Red_Team/01_Red_Team_Adversarial_Vulnerability_Audit",
            "RED-TEAM ADVERSARIAL VULNERABILITY AUDIT [DRAFT]",
            "Honest Steel-Manning of Strongest Crown, Corporate, Lender & Procedural Defenses",
            [
                ("1. Purpose (Zero Blind Spots)", [
                    "Following the Cuba Baseline adversarial standard, every proposed litigation track is audited against the strongest defenses opposing counsel will deploy."
                ]),
                ("2. Ranked High-Severity Vulnerabilities", [
                    "| # | Defense / Vulnerability | Severity | Mitigation / Strategic Pivot |",
                    "| :---: | :--- | :---: | :--- |",
                    "| 1 | **Mikisew Cree (2018) Parliamentary Shield** — no duty to consult on Bill C-39 passage itself | `CRITICAL` | NEVER plead Parliament breached consultation by passing Bill C-39; target **executive OICs, designations, regulations & permits**! |",
                    "| 2 | **NLCA Art. 2.7.1 Cede/Release/Surrender** — extinguishes unenumerated pre-1993 Aboriginal title claims | `CRITICAL` | Ground claims in **enumerated treaty rights (Arts. 5, 11, 12, 23, 24, 25)**, post-1993 breaches, *Honour of the Crown* declarations, and non-title tort/fiduciary claims (verify exact release wording!). |",
                    "| 3 | **Prior Settlement Releases** — IRSSA (2006), NTI (2015, $255.5M), *McLean* (2019), Sixties Scoop (2018), Nunavik (2024) | `CRITICAL` | Audit exact release clauses; restrict class definitions strictly to **non-released claims, future wrongs & excluded cohorts**. |",
                    "| 4 | **Standing & Mandate** — third-party NGOs/alliances lack standing over Inuit/Métis rights | `HIGH` | NO filing without formal retainer & band/Inuit-org/individual mandate; screen public-interest standing (*Downtown Eastside*, 2012 SCC 45). |",
                    "| 5 | **Limitations & Laches** (1452-1980s claims) | `HIGH` | Use *MMF* (2013 SCC 14) **declaratory pathway**, continuing-wrong framing, discoverability, and statutory abuse exceptions. |",
                    "| 6 | **CCAA Stay of Proceedings** (Baffinland stay to Mar. 31, 2027) | `HIGH` | Move inside ONSC Commercial List for leave/intervention under *Redwater* (2019 SCC 5) — do NOT file forbidden parallel suit during stay! |",
                    "| 7 | **Unverified Citations / Dollar Figures** (defamation & Rule 57/credibility risk) | `HIGH` | Keep `[PENDING_PRIMARY_SOURCE]` tag active until Phase G local PDF hash verification completes. |",
                    "| 8 | **Overlapping First Nations / Métis / Inuit Claims** (e.g., Bill C-53 friction) | `MEDIUM` | Maintain explicit non-conflation walls; coordinate via sister repos & Nation-to-Nation dialogue. |",
                    "| 9 | **Genocide *Dolus Specialis* Threshold** | `MEDIUM` | Distinguish TRC cultural genocide, MMIWG structural findings, and ICJ criminal/state-intent standard rigorously. |",
                    "| 10 | **Canada Non-Ratification** of ILO C169 & ACHR | `MEDIUM` | Do NOT plead binding ILO C169 or Inter-American Court jurisdiction against Canada. |",
                ]),
            ],
        ),
        (
            "07_Strategic_Doctrines_and_Red_Team/02_Negotiation_Restitution_and_CoGovernance_Framework",
            "NEGOTIATION, RESTITUTION & CO-GOVERNANCE FRAMEWORK [DRAFT]",
            "Structured Non-Monetary & Equitable Remedies Pending Forensic Quantification",
            [
                ("1. Pillar Architecture (Unquantified Pending Expert Accounting)", [
                    "- **Pillar 1 — Binding FPIC & Bill C-39 Arctic Carve-Out:** Executive policy/statutory amendment exempting Inuit Nunangat and modern-treaty territories from compressed 1-year caps and unilateral 'Regions of National Interest' designations without co-management & Inuit consent.",
                    "- **Pillar 2 — Perpetual Arctic Environmental Remediation Trust:** Full cash-backed financial security covering Giant Mine-analogous risks, DEW Line/NWS follow-on, Jericho/Lupin, and Baffinland closure — legally bankruptcy-remote (*Redwater* aligned).",
                    "- **Pillar 3 — Devolution Parity & Subsurface Royalty Sharing:** Fair royalty/revenue allocation protecting Nunavut & Inuit self-determination post-April 1, 2027.",
                    "- **Pillar 4 — Archival Repatriation & Identity Restoration:** Full digitized public access to LAC RG10/15/22/29/85, HBCA 1670-2025, church, and Nanilavut burial records.",
                    "- **Pillar 5 — Food Sovereignty & Retail Competition:** Reform of Nutrition North Canada shifting subsidies from southern retail monopolies directly to Inuit-owned co-ops, harvesters, and community supply hubs.",
                    "- **Pillar 6 — Métis-Inuit Truth & Historical Accountability Commission:** Independent forensic accounting of HBC 1670-2025 dividends/land sales and RG15 scrip losses (unquantified until audited!)."
                ]),
            ],
        ),

        # --- 08_Trial_and_Appellate_Prep ---
        (
            "08_Trial_and_Appellate_Prep/01_Joint_Evidentiary_and_PreTrial_Protocol_Draft",
            "JOINT EVIDENTIARY & PRE-TRIAL PROTOCOL [DRAFT]",
            "Document Authentication, Cryptographic Hashing, Elder Testimony & Confidentiality Rules",
            [
                ("1. Authentication & SHA-256 Chain of Custody", [
                    "All documentary exhibits tracked via FIPS 180-4 SHA-256 sidecar metadata (`03_Evidentiary_Exhibits/Immutable_Ledger/`), tendered with custodian affidavits under the *Canada Evidence Act*, R.S.C. 1985, c. C-5, ss. 18-30 (judicial notice of public statutes, public books, business records)."
                ]),
                ("2. Elder Testimony & Interpretation Protocol", [
                    "Provide certified Inuktitut (dialect-matched: Inuinnaqtun/Qikiqtani/Kivalliq!) and Michif interpretation; hold Elder evidence sessions inside home communities with trauma-informed supports; record video/audio with community-consented archival ownership per *Delgamuukw* (`INU-VEC-0216`)."
                ]),
            ],
        ),
        (
            "08_Trial_and_Appellate_Prep/02_Expert_Witness_Disciplines_and_Terms_of_Reference",
            "EXPERT WITNESS DISCIPLINES & TERMS OF REFERENCE [DRAFT]",
            "Independent Expert Roster Specifications (Zero Experts Yet Retained)",
            [
                ("1. Required Disciplines", [
                    "- **1. Arctic & Constitutional Historian:** 1576-1999 British/Canadian sovereignty, 1880 Order, 1924 Act, 1953-55 relocations, 1957-58 Garry Lake.",
                    "- **2. Métis Ethnogenesis & Scrip Historian:** 1605-1610 Acadia/Brûlé, 1740s Great Lakes, 1811-1885 Red River/Batoche, LAC RG15 scrip audit.",
                    "- **3. Forensic Accountant & Economic Historian:** HBC 1670-1870 dividends, 1869-70 7M-acre land sales, CPR 1885, ESTMA royalty ratios, Nutrition North pass-through, Baffinland CCAA balance sheets.",
                    "- **4. Inuit Qaujimajatuqangit (IQ) & Oral-History Expert:** Community-endorsed cultural context & harvesting impacts.",
                    "- **5. Environmental Toxicologist / Hydrogeologist:** Arsenic (Giant Mine comparator), PCBs/PFAS (DEW Line/NWS), tailings & Arctic marine acoustics (narwhal/bowhead).",
                    "- **6. International Human-Rights Law Expert:** UNDRIP, ICERD, ICCPR/ICESCR, IACHR, ARSIWA Art. 14, Genocide Convention *dolus specialis*."
                ]),
            ],
        ),
        (
            "08_Trial_and_Appellate_Prep/03_Appellate_and_SCC_Leave_Strategy_Framework",
            "APPELLATE & SUPREME COURT LEAVE STRATEGY (SUPREME COURT ACT s. 40) [DRAFT]",
            "Framing Questions of National Public Importance for Ultimate Apex Review",
            [
                ("1. Candidate s. 40 Public-Importance Questions", [
                    "- Whether federal executive designations or early authorizations under omnibus fast-track legislation (Bill C-39) can override modern-treaty co-management paramountcy under s. 35(3) and *NuPPAA*.",
                    "- Whether *UNDA* s. 5 creates enforceable interpretive limits constraining statutory timeline compression.",
                    "- Whether *Redwater* (2019 SCC 5) applies symmetrically to federal/territorial mine reclamation & Inuit IIBA covenants in *CCAA* proceedings (Baffinland).",
                    "- Whether cumulative-impacts infringement (*Yahey*) governs modern comprehensive land-claim harvesting areas."
                ]),
            ],
        ),

        # --- 09_Enforcement_and_Restitution ---
        (
            "09_Enforcement_and_Restitution/01_Domestic_and_Cross_Border_Remediation_Trust_Architecture",
            "ARCTIC REMEDIATION & RESTITUTION TRUST ARCHITECTURE [DRAFT]",
            "Bankruptcy-Remote Environmental & Community Wealth Governance Specification",
            [
                ("1. Design Invariants", [
                    "- **Bankruptcy-Remote Escrow:** Separate statutory/charitable trust outside debtor estate (immune to CCAA s. 11.3/SISP stripping — compare Baffinland 2026 & Royal Oak 1999!).",
                    "- **Inuit Majority Governance:** Co-governed trustee board anchored in NTI/QIA/KivIA/KitIA + independent auditor; zero unilateral federal veto (lesson of 2015 NTI arbitration reform!).",
                    "- **Full-Cost Perpetual Funding:** Independent annual engineering update indexed to Arctic sealift/permafrost-thaw inflation (avoiding Giant Mine $1B → $4.38B escalation surprise!)."
                ]),
            ],
        ),
        (
            "09_Enforcement_and_Restitution/02_Corporate_Supply_Chain_ESGs_Investor_Notice_and_Monitoring_Matrix",
            "CORPORATE DISCLOSURE, ESG & OECD NCP MONITORING MATRIX [DRAFT]",
            "Lawful Investor-Transparency & Responsible-Business-Conduct Tracking (Zero Defamatory Assertions)",
            [
                ("1. Lawful Accountability Channels", [
                    "Note: All channels below rely strictly on **audited public disclosures** (ESTMA, SEDAR+, FTI Monitor, OAG, NIRB) and lawful institutional mechanisms — never unverified allegations.",
                    "| Corporate / Credit Entity | Public Project / Exposure | Lawful Accountability Channel |",
                    "| :--- | :--- | :--- |",
                    "| ArcelorMittal / EMG / NIO / Oaktree / Hartree | Baffinland Mary River Mine (CCAA May 2026) | ONSC Commercial List; EU/OECD NCP; steel-buyer ESG diligence; lender Equator Principles inquiry |",
                    "| Export Development Canada (EDC) | Baffinland DIP Lender (Crown corp.) | ATIP; Auditor General; Parliamentary committee; EDC Human Rights Policy review |",
                    "| Agnico Eagle Mines Ltd. | Meadowbank, Amaruq, Meliadine, Hope Bay | ESTMA filings; TSX/SEC disclosures; shareholder proxy engagement; NIRB compliance |",
                    "| B2Gold Corp. | Back River / Goose Project | ESTMA; NI 43-101 caribou/ice-road disclosures; shareholder ESG queries |",
                    "| MMG Ltd. (China Minmetals) | Izok Corridor (paired w/ Grays Bay) | HKEX filings; Investment Canada Act / national-security & FPIC review; NIRB |",
                    "| Orano Canada Inc. | Kiggavik Uranium tenure | French Duty of Vigilance Law (*Loi de vigilance*, 2017!); OECD NCP France |",
                    "| The North West Company Inc. | Northern / NorthMart / Nutrition North | TSX disclosures; OAG audit; federal subsidy pass-through monitoring |",
                    "| Glencore plc / Vale S.A. | Raglan (Nunavik) / Voisey's Bay (Labrador) | Swiss/global ESG disclosures; ESTMA; IBA compliance reviews |",
                ]),
            ],
        ),
    ]

    for rel, title, sub, secs in docs:
        write_md_and_docx(rel, title, sub, secs)

    # Also emit structured companion CSVs and Cypher graph schema!
    # 1. 02_Discovery_and_Evidentiary/04_Discovery_Target_Matrix.csv
    disc_csv = REPO_ROOT / "02_Discovery_and_Evidentiary" / "04_Discovery_Target_Matrix.csv"
    with open(disc_csv, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["target_id", "custodian", "mechanism", "scope", "linked_vectors", "status"])
        rows = [
            ("DISC-001", "Privy Council Office / Justice Canada", "ATIP (R.S.C. 1985, c. A-1)", "Bill C-39 & C-5 policy/s.35/UNDA analyses", "INU-VEC-0002;0004;0012", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-002", "CIRNAC / ISC", "ATIP", "2024 Devolution royalty annexes; 2019 QTC MOU; 2024 Nunavik $45M; FCSI Nunavut; Nutrition North CSVs", "INU-VEC-0014;0015;0050;0075;0078", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-003", "Export Development Canada (EDC)", "ATIP / Public Disclosures", "Baffinland CCAA DIP financing & ESG/HR review", "INU-VEC-0061;0225", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-004", "DND / NORAD", "ATIP", "DEW Line/NWS remediation certs, PFAS/PCB logs, Nanisivik Naval Facility", "INU-VEC-0070;0097;0099", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-005", "Library and Archives Canada (LAC)", "Archival / ATIP", "RG10 (Pass/Davin), RG15 (Métis Scrip), RG22/RG85 (High Arctic/Garry Lake/E-numbers/Qimmiit), RG29 (C.D. Howe/TB)", "INU-VEC-0001;0092;0094;0096;0107;0136;0157", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-006", "HBCA / Archives of Manitoba & A&M Monitor", "Archival / ONSC CCAA", "1670-1870 dividends, 7M-acre land sales, 1987 Northern Stores, 2025 Charter auction", "INU-VEC-0063;0122;0130;0221", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-007", "FTI Consulting / Baffinland / ArcelorMittal / Oaktree / Hartree", "ONSC CCAA Production", "Phase 2 capex, bonding, SISP bids, DIP terms, marine-mammal logs", "INU-VEC-0061;0062;0076", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-008", "Oblates / Grey Nuns / Anglican Arctic / Moravian Archives", "Non-Party Request / Subpoena", "Sacramental, burial, hostel staffing & federal grant records", "INU-VEC-0102;0103;0106;0195", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-009", "UK National Archives (Kew)", "UK FOI 2000 / Archival", "1670 Charter, 1769 Moravian grant, 1868-70 Deed, 1880 Arctic Order", "INU-VEC-0122;0124;0190;0195", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-010", "US NARA (College Park)", "US FOIA (5 U.S.C. § 552)", "Crystal II (Iqaluit 1942), DEW Line USAF hazmat/construction", "INU-VEC-0097;0098", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-011", "Vatican Apostolic Archive", "Archival Inquiry", "1452/1455/1493/1537 bulls & Oblate records", "INU-VEC-0017;0181;0182;0183;0187", "PENDING_COUNSEL_APPROVAL"),
            ("DISC-012", "The North West Company Inc.", "Regulatory / Subpoena", "Nutrition North subsidy pass-through ledgers & freight invoices", "INU-VEC-0078", "PENDING_COUNSEL_APPROVAL"),
        ]
        w.writerows(rows)

    # 2. 07_Strategic_Doctrines_and_Red_Team/03_Network_Topology_Schema.cypher
    cypher = """// Network Topology Graph Schema — turtle-island-ca-nu-nunavut-inuit-master-litigation
// Neo4j / Cypher schema mirroring Cuba Baseline Topology_Mapping/
CREATE CONSTRAINT vector_id_unique IF NOT EXISTS FOR (v:EvidenceVector) REQUIRE v.vector_id IS UNIQUE;
CREATE CONSTRAINT actor_name_unique IF NOT EXISTS FOR (a:Actor) REQUIRE a.entity IS UNIQUE;
CREATE CONSTRAINT artifact_id_unique IF NOT EXISTS FOR (s:SourceArtifact) REQUIRE s.source_id IS UNIQUE;

// Node Labels:
// (:EvidenceVector {vector_id, vector_name, year_start, year_end, era, stratum, sector, significance, status, sha256_hash})
// (:Actor {entity, category, first_year, last_year, span_years, vector_count, traceability_tier})
// (:SourceArtifact {source_id, url, http_status, bytes, sha256, captured_at, evidentiary_status})
// (:CorporateLineage {chain_id, title})
// (:StatuteOrCase {citation, jurisdiction, verification_status})

// Relationship Types:
// (:EvidenceVector)-[:LINKED_TO {bidirectional: true}]->(:EvidenceVector)
// (:Actor)-[:PARTICIPATED_IN {role, interest}]->(:EvidenceVector)
// (:EvidenceVector)-[:ANCHORED_BY]->(:SourceArtifact)
// (:EvidenceVector)-[:ANTECEDENT_OF]->(:EvidenceVector)
// (:Actor)-[:SUCCESSOR_OF {instrument, year}]->(:Actor)
// (:CorporateLineage)-[:INCLUDES]->(:EvidenceVector)
// (:EvidenceVector)-[:CITES]->(:StatuteOrCase)
"""
    (REPO_ROOT / "07_Strategic_Doctrines_and_Red_Team" / "03_Network_Topology_Schema.cypher").write_text(cypher, encoding="utf-8", newline="\n")

    # 3. 09_Enforcement_and_Restitution/03_Arctic_Environmental_Remediation_Liability_Schedule.csv
    env_csv = REPO_ROOT / "09_Enforcement_and_Restitution" / "03_Arctic_Environmental_Remediation_Liability_Schedule.csv"
    with open(env_csv, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["site_id", "site_name", "region", "historical_operator", "primary_contaminant_or_risk", "known_public_budget_cad", "status", "vector_id", "verification_note"])
        erows = [
            ("ENV-001", "Giant Mine", "Yellowknife, NWT (comparator cited by Sen. Karetak-Lindell)", "Giant Yellowknife / Royal Oak Mines (bankrupt 1999)", "237,000 tonnes arsenic trioxide", "4,380,000,000 (2005-2038 approved TB budget)", "ACTIVE_REMEDIATION", "INU-VEC-0072", "Verify exact TB date at NUN-SRC-033"),
            ("ENV-002", "DEW Line (Canadian Arctic Sites)", "Inuit Nunangat (NU/NWT/YT/QC/NL)", "USAF / DND / Western Electric", "PCBs, asbestos, fuel drums, heavy metals", "UNQUANTIFIED_PENDING_OAG_AUDIT", "REMEDIATED_AND_MONITORED", "INU-VEC-0097", "Exact total CAD PENDING_PRIMARY_SOURCE"),
            ("ENV-003", "North Warning System (NWS)", "Inuit Nunangat", "NORAD / DND / contractors", "Fuel, PFAS, localized debris", "UNQUANTIFIED_PENDING_DND_AUDIT", "ACTIVE_OPERATION", "INU-VEC-0099", "ATIP target DISC-004"),
            ("ENV-004", "North Rankin Nickel Mine", "Rankin Inlet, NU", "North Rankin Nickel Mines Ltd. (1957-1962)", "Tailings / heavy metals / closure legacy", "UNQUANTIFIED_PENDING_FCSI", "LEGACY_SITE", "INU-VEC-0069", "Check FCSI open-data dump"),
            ("ENV-005", "Nanisivik Mine & Naval Facility", "Arctic Bay, NU", "MRI / Breakwater (18% fed. equity) / DND", "Lead-zinc tailings / marine port", "UNQUANTIFIED_PENDING_FCSI", "MONITORING_AND_DUAL_USE", "INU-VEC-0070", "Check Public Accounts"),
            ("ENV-006", "Polaris Mine", "Little Cornwallis Island, NU", "Cominco / Teck (1982-2002)", "Lead-zinc tailings / permafrost cap", "UNQUANTIFIED_PENDING_FCSI", "POST_CLOSURE_MONITORING", "INU-VEC-0070", "Check Teck closure filings"),
            ("ENV-007", "Jericho Diamond Mine", "Kitikmeot, NU", "Tahera (receivership) / Shear Diamonds (abandoned)", "Orphaned pit/kimberlite/fuel/structures", "UNQUANTIFIED_PENDING_CIRNAC", "ORPHANED_LIABILITY", "INU-VEC-0068", "Check CIRNAC Contaminated Sites"),
            ("ENV-008", "Lupin Gold Mine", "Contwoyto Lake, NU", "Echo Bay / Kinross / Mandalay", "Tailings/cyanide-era gold mine closure", "UNQUANTIFIED_PENDING_NWB", "CLOSURE_CARE", "INU-VEC-0068", "Check NWB security bond"),
            ("ENV-009", "Mary River Iron Ore Mine & Milne Port", "North Baffin, NU", "Baffinland Iron Mines (CCAA May 15, 2026)", "Dust/marine noise/closure bonding risk", "UNQUANTIFIED_PENDING_FTI_NWB", "ACTIVE_CCAA_RISK", "INU-VEC-0061", "Priority Redwater review"),
        ]
        w.writerows(erows)

    print(f"LITIGATION PACKAGES BUILT: {len(docs)} MD+DOCX pairs ({len(docs)*2} files) + 2 CSVs + 1 Cypher schema.")

if __name__ == "__main__":
    main()
