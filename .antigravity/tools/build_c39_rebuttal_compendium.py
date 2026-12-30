#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates 04_Motions_and_Briefs/06_Bill_C39_SC2026_c36_Exhaustive_Inuit_Defense_and_Rebuttal_Compendium.{md,docx}
Grounded in the ACTUAL locally SHA-256-hashed Royal Assent texts:
  - NUN-SRC-041: Bill C-39 (45-1), Building Canada Strong Act, S.C. 2026, c. 36 (1,628,774 B, SHA-256 248698538bce130e...)
  - NUN-SRC-042: Bill C-5 (45-1), One Canadian Economy Act, S.C. 2025, c. 2 (221,856 B, SHA-256 d57e47fe8a05a8f0...)
  - NUN-SRC-007: LEGISinfo C-39 (45-1) vote ledger (Time Allocation Vote 210, Report Stage Votes 217-231, 3rd Reading Vote 239)
Steel-mans ALL 18 proponent/Crown/industry arguments and delivers verbatim statutory + constitutional + evidentiary rebuttals
with honest Confidence Bands and zero claims of 'irrefutability' prior to court adjudication.
"""
import pathlib
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
GEN_DATE = "2026-12-30"
OUT_BASE = REPO_ROOT / "04_Motions_and_Briefs" / "06_Bill_C39_SC2026_c36_Exhaustive_Inuit_Defense_and_Rebuttal_Compendium"

ARGUMENTS = [
    (
        "ARG-01", "Economic Urgency & U.S. Tariff / Competitiveness Defense",
        "Proponents (Cabinet, Business Council of Canada, Chambers of Commerce) argue Canada faces existential trade/tariff shocks and sluggish capital deployment requiring expedited approvals.",
        "Economic urgency cannot override constitutionalized s. 35(3) modern-treaty rights or justify skipping *Clyde River* consultation standards. Even *Sparrow* (1990) and *Tsilhqot'in* (2014) strictly test compelling objectives for *minimal impairment* and *fair compensation* — mere speed/GDP convenience fails when treaty-compliant co-management (NPC/NIRB/NWB) already exists. Moreover, rushing unvetted projects manufactures catastrophic *economic* losses: Baffinland sank ~\$1.4B+ pre-approval before its Nov. 2022 rejection and entered **CCAA insolvency (May 15, 2026, `INU-VEC-0061`)**; Giant Mine's gold rush dumped **\$4.38B** onto taxpayers (`INU-VEC-0072`).",
        "HIGH (for project-level challenges) / MEDIUM (policy weight in *Sparrow*)",
        "`S.C. 2026, c. 36`; *R. v. Sparrow*, [1990] 1 S.C.R. 1075; `INU-VEC-0061`, `0072`",
    ),
    (
        "ARG-02", "Parliamentary Sovereignty Shields Law-Making (*Mikisew Cree*, 2018)",
        "Crown counsel's #1 motion-to-strike defense: Parliament has no judicially enforceable duty to consult Indigenous peoples before enacting legislation, so challenging Bill C-39's passage must be struck.",
        "CONCEDED AS TO PARLIAMENTARY PASSAGE — **neutralized by targeting executive conduct!** This defense does NOT shield: (a) Governor in Council `s. 8.2(1)/(3)/(4)` Orders designating Regions of National Interest; (b) `s. 8.4(1)` authorization documents; (c) `s. 8.3(1)` / `s. 8.4(3)` requirement waivers; (d) `s. 8.5` post-hoc condition stripping; (e) `s. 8.6` subdelegated officer decisions; or (f) **substantive s. 35(3) NLCA infringement** once enacted law/orders impair treaty rights (*Sparrow*/*Restoule*!). **Forum catch (`s. 114`):** challenge `s. 5`/`s. 8.2` OICs directly in the **Federal Court of Appeal** (`Federal Courts Act` s. 28(1)(a)), NOT the Trial Division!",
        "HIGH (avoiding strike trap; verify 2018 SCC citation)",
        "`S.C. 2026, c. 36, ss. 8.2-8.6, 114-115`; *Mikisew Cree* (2005/2018); `INU-VEC-0056`",
    ),
    (
        "ARG-03", "'The Bill Contains 34 References to Section 35 — Rights Are Protected'",
        "Ministers assert the Act preserves Aboriginal and treaty rights because `section 35 of the Constitution Act, 1982` appears **34 times** in `S.C. 2026, c. 36` (and federal *Interpretation Act* rules apply).",
        "Textual illusion exposed by our SHA-256-hashed audit of `NUN-SRC-041` (468,018 chars): `S.C. 2026, c. 36` contains **0** non-derogation clauses (`derogat` = 0, `abrogat` = 0), **0** actual mentions of `Inuit` (the 2 regex hits were inside `'continuity'`!), **0** `Métis`, **0** `NuPPAA`, **0** `land claim`, **0** `modern treaty`, **0** `treaty`, **0** `Arctic`, **0** `UNDRIP`/`United Nations Declaration`, and **0** `free, prior` consent. Its lone mention of `Nunavut` merely *excludes* Nunavut territorial laws from `'federal law'` in Part 2. Mentioning `'must be consulted'` (`s. 8.4(2)(d)`) inside a compressed deeming/waiver machine **omits accommodation, FPIC, funding, translation, and Inuit Qaujimajatuqangit**.",
        "HIGH (textual omission verified verbatim in NUN-SRC-041)",
        "`S.C. 2026, c. 36` (`NUN-SRC-041`, SHA-256 `248698538bce130e...`)",
    ),
    (
        "ARG-04", "'No Project Can Bypass Consultation — s. 8.2(7) & s. 8.4(2)(d) Require Consultation'",
        "The Crown argues `s. 8.2(7)` requires the Minister to be satisfied adequate consultation occurred, and `s. 8.4(2)(d)` mandates consultation before issuing an authorization document.",
        "Fatal constitutional defect: **subjective ministerial self-certification ≠ objective constitutional adequacy.** `s. 8.2(7)` uses `'the Minister must be satisfied ... as a result of any relevant regional assessments ... or by any other means'` — creating a self-grading gatekeeper! Under *Haida Nation* (2004 SCC 73) and *Clyde River* (2017 SCC 40), **courts** determine whether consultation was deep, accessible, translated, funded, and capable of altering outcomes (NOT a minister checking `'or by any other means'`). Worse: `s. 8.2(6)(d)` buries `'advance the interests of Indigenous peoples'` as one **optional** `'may consider'` factor out of five!",
        "HIGH (courts owe zero deference to Crown self-grading of s. 35 adequacy)",
        "`S.C. 2026, c. 36, ss. 8.2(6)(d), 8.2(7), 8.4(2)(d)`; *Clyde River*, 2017 SCC 40",
    ),
    (
        "ARG-05", "'Regional Assessments Are Required First — s. 8.2(5)(a) Safeguards the North'",
        "Proponents emphasize `s. 8.2(5)(a)` forbids a Region of National Interest order until a regional assessment under `IAA` ss. 92–93 `'or under any law that provides for such an assessment in the territories'` is completed.",
        "**TURN THIS PROVISION AGAINST THE CROWN!** In Nunavut, the constitutionally entrenched land-use/assessment law is **NLCA Articles 11–12 & `NuPPAA` (`S.C. 2013, c. 14`)** administered by **NPC & NIRB**. Therefore: (1) any federal-only regional assessment bypassing NPC/NIRB fails `s. 8.2(5)(a)` **and** breaches NLCA paramountcy; (2) `s. 8.2(5)(b)` only requires the Cabinet to `'take into account'` (not follow!) the report; and (3) `s. 8.2(9.1)` explains how the report informed the order **only after** the order is already made!",
        "HIGH (strong statutory-condition precedent hook)",
        "`S.C. 2026, c. 36, ss. 8.2(5)(a)-(b), 8.2(9.1)`; `NuPPAA`, S.C. 2013, c. 14",
    ),
    (
        "ARG-06", "'The s. 8.3(1) Deeming Clause Does Not Skip Safety — s. 8.3(2)-(3) Clarifies Proponents Must Comply'",
        "Defenders cite `s. 8.3(2)` (*proponent must take required measures*) and `s. 8.3(3)` (*document not issued solely on deeming*) as proof that deeming is harmless paperwork.",
        "Read the next paragraph! **`s. 8.4(3)` guts `s. 8.3(2)`**, empowering the Minister to **waive any proponent-required measure** if `'satisfied ... [it] is no longer required'`, and **`s. 8.4(4)` deems the single document to meet ALL statutory requirements under every listed enactment** — while **`s. 8.3(1)` literally predetermines every statutory finding, determination, and opinion `'in favour of permitting the project'`**! Pre-ordaining favourable outcomes destroys the statutory integrity of *Fisheries Act*, *SARA*, *CEPA*, and *Navigable Waters Act* checks (see `Schedule 5`, `s. 91`) — textbook violation of the *Honour of the Crown* requirement of an open mind before consultation completes!",
        "HIGH (irreconcilable with open-minded consultation under *Haida*)",
        "`S.C. 2026, c. 36, ss. 8.3(1)-(3), 8.4(3)-(4), 91 (Sched. 5)`",
    ),
    (
        "ARG-07", "'We Can Amend Conditions Anytime' — Adaptive Management Defense (`s. 8.5`)",
        "The Crown argues `s. 8.5(1)` lets ministers add protective conditions later if environmental problems arise.",
        "Double-edged weapon: `s. 8.5(1)` expressly lets the Minister **`'remove or amend any condition'`** — meaning a future cabinet or **`s. 8.6` subdelegated bureaucrat** can strip caribou, marine-noise, or tailings conditions post-approval with zero public hearing, zero NIRB vote, and zero Inuit consent (only consultation *'before exercising'* under `s. 8.5(3)(b)`!). Adaptive management *after* habitat destruction never cures irreparable harm (*RJR-MacDonald*!).",
        "HIGH",
        "`S.C. 2026, c. 36, ss. 8.5(1)-(3), 8.6(1)-(2)`",
    ),
    (
        "ARG-08", "'One-Year Timeline Just Cuts Duplication, Not Rigor'",
        "Supporters claim concurrent federal/territorial reviews maintain full scientific rigor inside a single 12-month clock.",
        "Empirically and ecologically absurd in the Arctic: Inuit Nunangat communities experience **4-month ice-free shipping windows, multi-year caribou calving cycles, extreme darkness, multi-dialect Inuktitut translation needs, fly-in remote hearings, and chronic capacity underfunding**. Contrast the **1977 Berger Inquiry** (which paused Arctic gas development **10 years** to protect Indigenous rights, `INU-VEC-0080`) and **Baffinland Phase 2** (multi-year hearings exposing marine-mammal threats invisible in 12 months!). Compressing science + Elder IQ + legal review into 12 months guarantees the exact *paper-dump failure* quashed in ***Clyde River*, 2017 SCC 40**!",
        "HIGH (as-applied evidentiary challenge upon first compressed review)",
        "`INU-VEC-0039`, `0062`, `0080`; *Clyde River*, 2017 SCC 40",
    ),
    (
        "ARG-09", "'Early Authorizations Are Minor / Reversible Preliminary Works'",
        "Industry argues early site prep before full EA completion lets proponents save financing time without prejudging final approval.",
        "Classic *fait accompli* coercion: physical clearing, blasting, roads, sealift laydown staging, and winter access routes fragment tundra/permafrost irreversibly and create massive **sunk-cost leverage** (exactly what happened when Baffinland sank ~\$1.4B+ pre-approval, then entered CCAA crisis!). Under *Haida*, meaningful consultation must occur *while project decisions remain genuinely open* — not after capital and bulldozers are entrenched.",
        "HIGH (strong irreparable-harm anchor under *RJR-MacDonald*)",
        "`INU-VEC-0003`, `0061`, `0062`; `04_Motions_and_Briefs/03_Draft_Motion_RJR_MacDonald`",
    ),
    (
        "ARG-10", "'Arctic Sovereignty, National Defense & Critical Minerals Require Federal Fast-Tracking'",
        "Proponents claim rapid northern ports, roads, and mines are vital to defend Canadian Arctic sovereignty and counter foreign powers.",
        "1. **Historical irony:** Canada has invoked Arctic sovereignty to justify **1880 annexation without Inuit consent (`0124`)**, **1953–1955 High Arctic human relocations (`0001`)**, and **1954–1957 DEW Line toxic dumping (`0097`)** — every time violating Inuit rights!\n2. **Foreign-SOE contradiction:** Major Nunavut critical-minerals corridors (e.g. Izok Lake / **MMG Ltd.**, majority-owned by Chinese SOE China Minmetals, `0066`; Kiggavik / French state-backed **Orano**, `0067`) undermine any naive 'sovereignty-first' pitch.\n3. **Inuit ARE Canada's Arctic sovereignty:** True security rests on respecting Inuit land-claims treaties, NOT alienating the permanent inhabitants (compare *Clyde River* & *Baker Lake*!).",
        "MEDIUM–HIGH (persuasive constitutional-balance / public-interest factor)",
        "`INU-VEC-0001`, `0066`, `0067`, `0097`, `0124`",
    ),
    (
        "ARG-11", "'Federal Overriding Power Is Valid Because Nunavut Is a Territory (Not a Province)'",
        "Opposing counsel may argue *Reference re Impact Assessment Act*, `2023 SCC 23` federalism limits do NOT block Parliament inside territories under s. 91 / Constitution Act, 1871.",
        "**Precisely why modern-treaty paramountcy bites harder in Nunavut!** Unlike unceded or provincial jurisdictions, **NLCA (`S.C. 1993, c. 29`)** is constitutionally protected under **`Constitution Act, 1982` s. 35(3)** — Parliament **cannot** use federal territorial power to unilaterally breach a modern treaty or nullify **NPC/NIRB/NWB/NWMB**. Moreover, Bill C-39 was enacted **106 days before** the target **April 1, 2027 Nunavut Devolution transfer (`INU-VEC-0011`, `0014`)** — creating bad-faith optics of taking back with one hand what Ottawa promised to devolve with the other!",
        "HIGH (distinguishes `2023 SCC 23` cleanly)",
        "`INU-VEC-0011`, `0013`, `0014`, `0033`, `0034`, `0035`",
    ),
    (
        "ARG-12", "'Bill C-39 Amendments to Fisheries, Navigable Waters, CEPA & SARA (`Schedule 5`) Keep Core Protections Intact'",
        "Government claims substituting single-window permits maintains equivalent protection across Canada's environmental laws.",
        "`Schedule 5` (`s. 91` of `S.C. 2026, c. 36`) targets the **exact four statutory gates protecting Inuit subsistence**: *Fisheries Act* `paras. 34.4(2)(b), 35(2)(b)` (fish kills/habitat = Arctic char/marine food web); *Navigable Waters Act* `ss. 7(6), 24(1)` (navigation = Northwest Passage/Milne/Bathurst inlets); *CEPA 1999* `s. 127(1)` (**ocean dumping!**); *SARA* `ss. 73(1)/(2)(c), 74` (**harm/killing of endangered/threatened species = caribou, narwhal, polar bear, bowhead!**). Collapsing independent scientific gatekeepers violates *Sparrow* priority allocation (conservation > Inuit food harvesting > commercial extraction) and *Yahey* cumulative-impacts thresholds!",
        "HIGH (verbatim statutory targeting proven in `NUN-SRC-041`)",
        "`S.C. 2026, c. 36, s. 91 (Sched. 5)`; *Sparrow*; *Yahey*, 2021 BCSC 1287",
    ),
    (
        "ARG-13", "'UNDRIP / UNDA Does Not Create a Veto — Canada Already Passed UNDA (2021)'",
        "Crown argues UNDRIP is an aspirational international declaration, and *UNDA* (`S.C. 2021, c. 14`) creates no Indigenous veto over Parliament.",
        "CONCEDE: *UNDA* is not a standalone legislative veto — **DO NOT overplead it as one!** Instead deploy it precisely: (a) **`UNDA` s. 5** creates a **binding statutory duty** on the Government of Canada to take all measures necessary to ensure federal laws are consistent with UNDRIP (Arts. 19 & 32(2) FPIC, Art. 10, Art. 29); (b) Bills C-5 (2025, 20 days to Royal Assent!) and C-39 (2026, **0** mentions of `UNDRIP`!) move *directly backward* from s. 5 — triggering the **presumption of statutory conformity** and **international treaty-body breaches** before **UN CERD EWUAP** (where Canada's own 2021 statute serves as an admission of the applicable norm!).",
        "MEDIUM (strong interpretive & UN leverage; weak standalone strike-down)",
        "`S.C. 2021, c. 14, s. 5`; `NUN-SRC-041`/`042`; `INU-VEC-0043`, `0212`",
    ),
    (
        "ARG-14", "'2022 Inuit Nunangat Policy Is Non-Binding Policy — Not Enforceable Law'",
        "Crown asserts internal policies create zero enforceable substantive rights.",
        "Correct that policy alone does not override a statute (*Baker* / legitimate expectations = procedural only) — **yet it demolishes Crown good-faith arguments!** In 2022, Canada committed whole-of-government co-development across Inuit Nunangat (`INU-VEC-0020`). Passing Bill C-39 four years later with **0 actual mentions of `Inuit`** — after **Time Allocation Vote 210 (`167–155`, Nov. 30, 2026)**, **weekend committee sittings (Nov. 21–22)**, **14 of 15 report-stage motions negatived**, and unamended Senate passage 6 days after APPA's warning — proves **foreseeable disregard** bearing directly on *bad-faith/equitable-remedy/costs* analysis and UN CERD scrutiny!",
        "MEDIUM (reinforces bad-faith & international record, not standalone cause)",
        "`INU-VEC-0020`; `NUN-SRC-007` (Votes 210, 217–231, 239)",
    ),
    (
        "ARG-15", "'Inuit Will Benefit From Jobs, Equity & Royalties — Economic Reconciliation!'",
        "Industry argues faster mines mean faster jobs, Inuit equity partnerships, and IIBA royalty streams.",
        "**Historical empirical rebuttal (70-year Arctic ledger):**\n- **1957–1962 North Rankin Nickel Mine** closed after 5 years leaving severe hardship (`INU-VEC-0069`).\n- **1976–2002 Nanisivik & 1982–2002 Polaris** depleted finite ore (`INU-VEC-0070`).\n- **Jericho Diamond Mine** went bankrupt/abandoned onto taxpayers (`INU-VEC-0068`).\n- **Giant Mine** left 237,000 t arsenic & **\$4.38B** public debt (`INU-VEC-0072`).\n- **1993 NLCA Art. 23** jobs still stalled near ~50% (vs. ~85% population), forcing a **\$1B lawsuit / \$255.5M settlement** (`INU-VEC-0038`)!\n- **2026 Baffinland CCAA** puts IIBA payments, jobs & closure bonds behind Oaktree, Hartree & EDC (`INU-VEC-0061`)!\nEconomic reconciliation requires **Inuit-paced consent, full cash reclamation bonds, and equity control** — NOT coerced 12-month corporate fast-tracks.",
        "HIGH (crushing empirical counter-narrative for courts, Senate & public)",
        "`INU-VEC-0038`, `0061`, `0068`–`0072`, `0225`",
    ),
    (
        "ARG-16", "'Transparency Is Preserved via Public Registry (`s. 8.7`) & Canada Gazette (`s. 8.2(9)`)'",
        "Proponents point to `s. 8.7` online registries and `s. 8.2(9)` *Canada Gazette* publication of reasons.",
        "**Post-hoc transparency ≠ democratic or constitutional notice!** `s. 8.2(9)` publishes the Order and reasons **`'as soon as feasible after it is made'`**; `s. 8.7(10)` gives **30 days *after* the Order** to post region details; and **`s. 8.2(8)`, `s. 8.4(11)`, and `s. 76` (`IAA s. 116`) strip ALL of these instruments from the *Statutory Instruments Act*** (removing pre-publication registration and Standing Joint Committee for the Scrutiny of Regulations review)! Under *Clyde River*, dumping opaque PDFs online *after* executive decisions violates accessible consultation.",
        "HIGH (exact statutory timing proven verbatim in `NUN-SRC-041`)",
        "`S.C. 2026, c. 36, ss. 76, 8.2(8)-(10), 8.4(11), 8.7`",
    ),
    (
        "ARG-17", "'Moving Judicial Reviews to the Federal Court of Appeal (`s. 114–115`) Speeds Up Justice'",
        "The Crown argues routing `s. 5`/`s. 8.2` OIC challenges directly to the FCA eliminates a redundant court layer.",
        "**Access-to-justice & fact-finding suppression:** By amending `Federal Courts Act` **`s. 28(1)(a)`** (`s. 114`) — and **retroactively pulling pending Federal Court cases upward (`s. 115(1)`)** — Bill C-39 strips remote Inuit communities of first-instance Federal Court trial-level record-building, interlocutory management, and accessible local sittings, while compressing appellate briefing timelines and preserving **no appeal as of right** (forcing costly **SCC leave under s. 40**!). Plus **`s. 156`** similarly funnels `CER Act` orders straight to the FCA.",
        "MEDIUM–HIGH (raises access-to-justice & constitutional s. 96/Rule-of-Law scrutiny; verify FCA Rule 300+ mechanics)",
        "`S.C. 2026, c. 36, ss. 114-115, 156`; *Federal Courts Act* s. 28(1)(a)",
    ),
    (
        "ARG-18", "'Inuit Already Released Pre-1993 Claims via NLCA Art. 2.7.1 — Historical Context Is Irrelevant!'",
        "Crown's ultimate historical firewall: NLCA (1993) extinguished unenumerated title, and prior apologies/settlements (2010, 2015, 2019, 2024) close history.",
        "**Four-part answer:** (1) **NLCA Art. 2.7.1 does NOT immunize *post-1993* or *future* 2026–2027 breaches** of enumerated NLCA Arts. 5, 11, 12, 23, 24, 25! (2) Historical continuum (`1000 CE → 2026`) is admissible **contextual/pattern evidence** proving *foreseeability*, *systemic breach*, *Honour of the Crown*, and *cumulative baseline* (*Yahey*, *Restoule*, *Delgamuukw*). (3) Pre-1993 events **outside** specific settlement releases (non-released subclasses, unremediated toxic legacies, *MMF* declaratory relief) remain legally live. (4) **2023 Vatican repudiation (`NUN-SRC-026`)** removes ecclesiastical legitimacy from underlying Discovery-era title assumptions.",
        "HIGH (with strict Red-Team release screening of exact executed PDFs!)",
        "`INU-VEC-0017`, `0019`, `0033`, `0038`, `0058`, `0077`; `NUN-SRC-026`",
    ),
]

def build():
    title = "BILL C-39 (S.C. 2026, c. 36) — EXHAUSTIVE INUIT LEGAL DEFENSE & 18-POINT COUNTER-ARGUMENT COMPENDIUM [DRAFT]"
    subtitle = "Anchored Verbatim in Locally SHA-256-Hashed Royal Assent Texts (NUN-SRC-041 & NUN-SRC-042) and Parliamentary Vote Record (NUN-SRC-007)"

    md = [
        f"# {title}",
        "",
        f"**{subtitle}**  ",
        f"**Generated:** {GEN_DATE} | **Status:** `DRAFT_FOR_QUALIFIED_CANADIAN_COUNSEL_REVIEW` — **NOT FILED — NOT LEGAL ADVICE**",
        "",
        "> **CANDOR & NON-IRREFUTABILITY NOTICE:** No legal draft is 'irrefutable' prior to judicial adjudication. "
        "Furthermore, **Bill C-39 is NO LONGER merely proposed**: it received **Royal Assent on Wednesday, December 16, 2026** as "
        "**`Statutes of Canada 2026, c. 36`** (`NUN-SRC-041`, 1,628,774 B, SHA-256 `248698538bce130e...`). "
        "This compendium steel-mans **all 18 core Crown, Cabinet, corporate, and industry arguments** supporting Bill C-39 (`S.C. 2026, c. 36`) "
        "and its precursor Bill C-5 (`S.C. 2025, c. 2`, `NUN-SRC-042`, SHA-256 `d57e47fe8a05a8f0...`), pairing each with verified statutory text, "
        "binding/persuasive Canadian authorities, historical corpus vectors, and honest **Confidence Bands**.",
        "",
        "## 1. Verified Forensic Audit of Enacted Bill C-39 (`S.C. 2026, c. 36`, 468,018 Chars)",
        "",
        "| Search Term / Statutory Element | Exact Count in `NUN-SRC-041` | Legal Significance |",
        "| :--- | :---: | :--- |",
        "| `Inuit` (actual references) | **0** *(2 substring hits inside `'continuity'`)* | Zero Inuit-specific protections in entire 468 KB omnibus Act |",
        "| `Métis` / `Metis` | **0** | Zero Métis-specific provisions |",
        "| `Nunavut` | **1** | Solely *excludes* Nunavut territorial laws from `'federal law'` (Part 2 digital trade) |",
        "| `NuPPAA` / `Nunavut Planning` | **0** | Treaty-mandated NIRB/NPC regime never harmonized |",
        "| `Arctic` | **0** | Zero Arctic ecological/climate safeguards |",
        "| `land claim` / `modern treaty` / `treaty` | **0** | Zero explicit modern-treaty paramountcy clause |",
        "| `derogat*` / `abrogat*` | **0** | Zero standalone non-derogation clause in operative text |",
        "| `UNDRIP` / `United Nations Declaration` | **0** | Zero reference to Canada's own 2021 `UNDA` (`S.C. 2021, c. 14`) |",
        "| `free, prior` (FPIC) | **0** | Zero FPIC requirement anywhere in the Act |",
        "| `section 35` (with NBSP-safe regex) | **34** | Consultation checkboxes — no accommodation, funding, translation, or consent gate |",
        "| `consent` (Indigenous) | **1** *(out of 7 total hits)* | Only confidentiality of disclosed Indigenous knowledge (`IAA s. 119`) |",
        "| `region of national interest` / `Regions of National Interest` | **25** *(19 + 6)* | Cabinet zoning override (`Schedule 3`, blank executive-filled schedule!) |",
        "| `exempt` | **36** | Widespread regulatory bypass/exemption architecture |",
        "| `Statutory Instruments Act` | **27** | Exempts `s. 8.2`, `s. 8.4`, `IAA s. 116` orders from standard SIA scrutiny |",
        "| `Federal Courts Act` (`ss. 114–115, 156`) | **7** | **Shifts judicial review of `s. 5`/`s. 8.2` OICs to Federal Court of Appeal!** |",
        "",
        "## 2. Verified Parliamentary Fast-Track Record (`NUN-SRC-007`, LEGISinfo)",
        "",
        "- **Bill C-5 (`S.C. 2025, c. 2`):** Tabled June 6, 2025 → Royal Assent June 26, 2025 (**20 calendar days!**). Contains **0** mentions of `Inuit`, `Nunavut`, `Métis`, or `derogat*` (UNDRIP cited once in non-binding preamble).",
        "- **Bill C-39 (`S.C. 2026, c. 36`):** First Reading Sept. 21, 2026 → 2nd Reading Oct. 8, 2026 (`Vote 178`, 296–26) → Legislative Committee Meetings 2–14 incl. **Saturday Nov. 21 & Sunday Nov. 22, 2026** → **Time Allocation (closure) `Vote 210` (Nov. 30, 2026: 167–155)** → **14 of 15 Report Stage amendment motions negatived** (`Votes 217–230`, Dec. 1, 2026; only `Motion 137` passed 291–25) → Hoist negatived `Vote 238` (153–169) → 3rd Reading `Vote 239` (Dec. 3, 2026: **169–153**) → Senate APPA Warning *More Than a Checkbox* (Dec. 10, 2026) → Senate Committee reported **WITHOUT amendment** (Dec. 15, 2026) → Senate 3rd Reading (Dec. 16, 2026, 58–21, Sen. Nancy Karetak-Lindell NO) → **Royal Assent Dec. 16, 2026**.",
        "",
        "## 3. Master 18-Point Proponent Argument vs. Inuit Legal Rebuttal Matrix",
        "",
    ]

    for aid, heading, prop, reb, band, cites in ARGUMENTS:
        md += [
            f"### {aid} — {heading}",
            f"- **Steel-Manned Crown / Proponent Argument:** {prop}",
            f"- **Inuit Legal & Evidentiary Rebuttal:** {reb}",
            f"- **Confidence Band:** `{band}`",
            f"- **Anchors:** {cites}",
            "",
        ]

    md += [
        "## 4. Open Weaknesses & Counsel Verification Queue (Honest Assessment)",
        "",
        "1. **Check *coming into force* dates (`ss. 93, 117, 158`)** inside `S.C. 2026, c. 36` to confirm which Divisions are immediately in force vs. Order-in-Council delayed.",
        "2. **Check `Federal Court of Appeal` Rule 300+ procedure** for `s. 28(1)(a)` applications targeting `s. 8.2` / `s. 5` OICs (vs. Trial Division `s. 18.1` for subordinate `s. 8.4`/`8.5`/`8.6` decisions — confirm exact jurisdictional split!).",
        "3. **Inspect `Part 1 Division 1` (`IAA` amendments, `ss. 2–93`)** line-by-line for any additional Nunavut/territorial carve-outs not yet extracted, plus **actual House/Senate Hansard text** of `Motion 137` (the lone adopted report-stage motion, 291–25!) and Sen. Karetak-Lindell's Dec. 2026 floor speech.",
        "4. **Verify exact executed text of NLCA Art. 2.7.1, Art. 11–12 & Art. 25** and **exact `Mikisew Cree` (2018 SCC)** neutral citation before filing.",
        "5. **Retain client mandate & qualified Canadian constitutional/Aboriginal-law counsel** prior to any filing or external assertion.",
    ]

    OUT_BASE.with_suffix(".md").write_text("\n".join(md).replace("\r\n", "\n") + "\n", encoding="utf-8", newline="\n")

    # Build DOCX twin
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.8); s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.85); s.right_margin = Inches(0.85)
        h = s.header.paragraphs[0]
        h.text = "DRAFT FOR QUALIFIED CANADIAN COUNSEL REVIEW — NOT FILED — NOT LEGAL ADVICE"
        h.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in h.runs:
            r.font.size = Pt(8); r.bold = True; r.font.color.rgb = RGBColor(0x88, 0, 0)

    tp = doc.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = tp.add_run(title); tr.bold = True; tr.font.name = "Georgia"; tr.font.size = Pt(14)
    sp = doc.add_paragraph(); sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sr = sp.add_run(subtitle); sr.italic = True; sr.font.name = "Georgia"; sr.font.size = Pt(9.5)

    for ln in md[4:]:
        if ln.startswith("## "):
            p = doc.add_heading(ln[3:], level=1)
            for r in p.runs: r.font.name = "Georgia"; r.font.size = Pt(12); r.font.color.rgb = RGBColor(0x10, 0x24, 0x45)
        elif ln.startswith("### "):
            p = doc.add_heading(ln[4:], level=2)
            for r in p.runs: r.font.name = "Georgia"; r.font.size = Pt(10.5); r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)
        elif ln.startswith("- "):
            p = doc.add_paragraph(ln[2:].replace("**", "").replace("`", ""), style="List Bullet")
            for r in p.runs: r.font.name = "Georgia"; r.font.size = Pt(9)
        elif ln.startswith("|"):
            p = doc.add_paragraph(ln.replace("**", "").replace("`", ""))
            for r in p.runs: r.font.name = "Consolas"; r.font.size = Pt(7.5)
        elif ln.strip():
            p = doc.add_paragraph(ln.lstrip("> ").replace("**", "").replace("`", ""))
            for r in p.runs: r.font.name = "Georgia"; r.font.size = Pt(9.2)
    doc.save(str(OUT_BASE.with_suffix(".docx")))
    print(f"BUILT COMPENDIUM: {OUT_BASE.with_suffix('.md')} + .docx ({len(ARGUMENTS)} argument-rebuttal pairs)")

if __name__ == "__main__":
    build()
