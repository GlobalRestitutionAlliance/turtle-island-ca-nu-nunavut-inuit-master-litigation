#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds full Cuba-baseline .antigravity operational suite for
turtle-island-ca-nu-nunavut-inuit-master-litigation:
  - 25 ACTIVE_SCAFFOLD agent specs + agent-registry.yaml
  - 30 ACTIVE_SCAFFOLD skill specs + skill-registry.yaml
  - 6 dataset registries + dataset-registry.yaml
  - 3 rules YAMLs
  - 6 templates + template-registry.yaml
  - tool-registry.yaml
  - 5 workflows + workflow-registry.yaml
Strict LF (\n). Zero fabricated deployment claims — all entries ACTIVE_SCAFFOLD.
"""
import pathlib
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
AG = REPO_ROOT / ".antigravity"
GEN_ISO = "2026-12-30T00:55:00-05:00"

def write_yaml(rel_path: str, data: dict):
    p = AG / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    text = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=110)
    p.write_text(text.replace("\r\n", "\n"), encoding="utf-8", newline="\n")

AGENTS = [
    ("agent-forum-and-compliance-tracker", "Track legal-forum pathways (Federal Court Rule 300, NCJ, ONSC Commercial List, SCC, CERD, IACHR, HRC/CESCR) and compliance with Canadian/international norms; maintain PENDING_PRIMARY_SOURCE discipline.", ["SCC Lexum", "LEGISinfo", "UN OHCHR", "OAS/IACHR"]),
    ("agent-archives-and-source-digger", "Survey and capture primary holdings from LAC (RG10/15/22/29/85), HBCA, NCTR, QTC, UK National Archives, Vatican Apostolic Archive, and US NARA.", ["LAC", "HBCA", "NCTR", "QTC", "UK TNA", "Vatican", "US NARA"]),
    ("agent-bill-c39-statutory-auditor", "Monitor Bill C-39 (45-1, Building Canada Strong Act) implementing regulations, Regions of National Interest Orders in Council, and omnibus deltas vs. Bill C-5 (2025), Bill C-39 (1998), IAA, NuPPAA, Fisheries, SARA, CEPA, and Labour Code.", ["LEGISinfo", "Canada Gazette", "Senate APPA"]),
    ("agent-devolution-transition-monitor", "Track Nunavut Lands and Resources Devolution Agreement (Jan. 18, 2024 -> Apr. 1, 2027 target) legislation, royalty-sharing clauses, and Bill C-39 override carve-outs.", ["CIRNAC", "Government of Nunavut", "NTI"]),
    ("agent-baffinland-ccaa-tracker", "Track In re Baffinland / Nunavut Iron Ore CCAA (May 15, 2026; stay to Mar. 31, 2027), FTI Monitor reports, SISP bids, EDC DIP priority, Oaktree/Hartree claims, and Redwater reclamation superpriority.", ["FTI Consulting", "ONSC Commercial List", "QIA", "NIRB"]),
    ("agent-hbc-nwc-lineage-forensic-accountant", "Trace 356-year HBC-NWC-North West Company Inc. corporate/land/retail lineage (1670 Charter -> 1869-70 Deed -> 1987 Northern Stores -> 2025 CCAA $18M Charter auction -> Nutrition North subsidies).", ["HBCA", "ONSC CCAA", "NRCan/Nutrition North", "SEDAR+"]),
    ("agent-arctic-mining-and-estma-auditor", "Audit ESTMA mandatory payment filings and closure bonding for Agnico Eagle, B2Gold, MMG/Minmetals (Izok), Orano (Kiggavik), De Beers, Glencore (Raglan), Vale (Voisey's Bay), and Teck/Cominco (Polaris).", ["NRCan ESTMA", "SEDAR+", "NIRB", "NWB"]),
    ("agent-contaminated-sites-and-dew-line-auditor", "Inventory Giant Mine ($4.38B), DEW Line, NWS, Jericho, Lupin, Nanisivik, Polaris, and FCSAP Nunavut liabilities via Public Accounts and OAG reports.", ["TBS FCSI", "CIRNAC", "DND", "OAG", "US NARA"]),
    ("agent-high-arctic-relocation-historian", "Cross-verify 1953-1955 Inukjuak/Pond Inlet -> Resolute Bay/Grise Fiord relocation memos, broken return promises, RCAP 1994 report, and 2010 apology.", ["LAC RG85", "RCAP", "Makivvik", "QIA"]),
    ("agent-qimmiit-and-rcmp-accountability-analyst", "Reconcile QTC testimony (Achieving Saimaqatigiingniq), 2006 RCMP self-review, 2019 Qikiqtani apology, and 2024 Nunavik $45M settlement.", ["QTC", "Makivvik", "LAC RCMP", "CIRNAC"]),
    ("agent-medical-evacuation-and-nanilavut-tracer", "Trace CGS C.D. Howe Eastern Arctic Patrol logs, E-/W-number mappings, southern TB sanatoria (Camsell, Mountain, Parc Savard, Ninette, Moose Factory), and Nanilavut grave records.", ["LAC RG29", "ITK Nanilavut", "QTC"]),
    ("agent-residential-day-schools-and-churches-auditor", "Audit Turquetil Hall, Stringer Hall, Grollier Hall, Churchill Vocational, 40+ federal day schools, Oblates/Grey Nuns/Anglican/Moravian archives, and IRSSA/McLean release scopes.", ["NCTR", "Oblate Archives", "Anglican Synod", "Moravian Archives"]),
    ("agent-cold-war-norad-sovereignty-analyst", "Track WWII Crimson Route (Crystal II/Iqaluit), DEW Line, Mid-Canada Line, NORAD, CFS Alert, Nanisivik Naval Facility, NWS, and 2022+ NORAD Modernization.", ["DND", "NORAD", "US NARA", "PBO"]),
    ("agent-metis-ethnogenesis-and-scrip-investigator", "Trace 1605-1610 Acadia/Brûlé contact -> 1740s Great Lakes Métis -> 1779/1783 NWC -> 1811-1816 Selkirk/Seven Oaks -> 1870 Manitoba Act -> LAC RG15 scrip fraud -> 1885 Batoche -> 1938 Alberta settlements.", ["LAC RG15", "HBCA", "Métis Museum", "Sister Métis Repo"]),
    ("agent-doctrine-of-discovery-and-imperial-law-scholar", "Analyze 1452 Dum Diversas, 1455 Romanus Pontifex, 1493 Inter caetera, 1537 Sublimis Deus, 1496 Cabot, 1577 Frobisher, 1670 Charter, 1763 Proclamation, 1880 Arctic Order, and 2023 Vatican repudiation.", ["Vatican Archive", "UK TNA", "Justice Laws Canada"]),
    ("agent-scc-constitutional-and-s35-counsel", "Synthesize s. 35, s. 91(24), Honour of the Crown, Sparrow, Delgamuukw, Powley, Haida, Mikisew Cree (2005/2018), MMF, Tsilhqot'in, Daniels, Clyde River, Yahey, Restoule, Dickson, and Bill C-92 (2024 SCC 5).", ["SCC Lexum", "CanLII", "Justice Laws Canada"]),
    ("agent-undrip-cerd-iachr-international-counsel", "Draft and track UNDRIP/UNDA s. 5 compliance gaps, CERD Early Warning/Urgent Action, IACHR/ADRIP petitions, ICCPR/ICESCR shadow reports, and ARSIWA Art. 14 continuing-wrong claims.", ["UN OHCHR", "CERD", "OAS/IACHR", "UNPFII"]),
    ("agent-cumulative-impacts-and-ecology-modeler", "Integrate mining, shipping, seismic, DEW Line, climate, and caribou/narwhal cumulative impacts under Yahey (2021 BCSC 1287) and Inuit Qaujimajatuqangit.", ["NIRB", "NPC", "NWMB", "ECCC", "ITK"]),
    ("agent-damages-and-reparations-economist", "Design unquantified damages methodologies (equitable compensation, unjust enrichment, reclamation trusts, intergenerational loss) — zero fabricated totals.", ["Public Accounts", "ESTMA", "HBCA", "StatsCan"]),
    ("agent-oral-history-and-iq-custodian", "Maintain Delgamuukw-compliant Elder interview, Inuktitut/Michif translation, free-prior-informed research consent, and cultural-sensitivity protocols.", ["QTC", "NCTR", "ITK Research Strategy"]),
    ("agent-omega-archival-harvester", "Execute lawful, rate-limited Phase F public-source captures with FIPS 180-4 SHA-256 sidecars and honest failure logs (zero anti-bot bypasses).", ["Immutable_Ledger", "EVIDENCE_INTAKE_LOG"]),
    ("agent-citation-gate", "Verify every statutory section, SCC neutral citation, docket ID, and quote against local hashed PDFs before allowing status upgrade beyond PENDING_PRIMARY_SOURCE.", ["Immutable_Ledger", "LEGAL_ACCURACY_REVIEW_CHECKLIST"]),
    ("agent-red-team-crown-defense-adversary", "Stress-test every pleading against Mikisew Cree (2018) law-making bar, NLCA Art. 2.7.1 releases, IRSSA/McLean/NTI settlement releases, limitations, CCAA stay, and defamation.", ["07_Strategic_Doctrines_and_Red_Team"]),
    ("agent-graph-topology-and-matrix-engineer", "Maintain bidirectional linked_vectors parity, regenerate timeline & actor matrix after every corpus edit, and enforce 10-point Vector/Node audit gates.", ["build_nunavut_framework.py", "audit_completeness.py"]),
    ("agent-esg-investor-and-oecd-ncp-tracker", "Monitor lawful public-disclosure, OECD NCP, institutional-investor, and export-credit accountability channels for Arctic extractive operators and lenders.", ["EDC", "ESTMA", "OECD NCP"]),
]

SKILLS = [
    ("forum-compliance-monitoring", "Track Canadian domestic and international forum deadlines, jurisdictional limits, and standing prerequisites."),
    ("source-retrieval-and-custody-protocol", "Capture public primary sources with .meta.json sidecars and SHA-256 hashes under PUBLIC_CAPTURE_UNAUTHENTICATED."),
    ("bill-c39-regulatory-delta-mapping", "Compare Bill C-39 (2026) amending clauses section-by-section against base acts, Bill C-5, NuPPAA, NLCA, and UNDA."),
    ("mikisew-2018-executive-target-scoping", "Frame s. 35 challenges against executive Orders in Council, designations, regulations, and permits rather than parliamentary passage alone."),
    ("nlca-art-2-7-1-release-triage", "Evaluate NLCA cede/release/surrender clauses against Crown breach, unenumerated implementation duties, and post-1993 wrongs."),
    ("settlement-release-bar-screening", "Screen proposed claims against IRSSA (2006), NTI (2015), McLean (2019), and Sixties Scoop (2018) class/treaty releases."),
    ("redwater-ccaa-reclamation-priority", "Apply Orphan Well v. Grant Thornton (2019 SCC 5) to assert environmental/closure obligations ahead of secured/DIP lenders in CCAA."),
    ("yahey-cumulative-effects-charting", "Aggregate multi-sector permits, shipping, military toxins, and climate stressors into cumulative treaty-infringement matrices."),
    ("delgamuukw-oral-history-admissibility", "Prepare Elder oral-history and Inuit Qaujimajatuqangit affidavits meeting Delgamuukw/Tsilhqot'in reliability safeguards."),
    ("estma-corporate-payment-auditing", "Extract and cross-tabulate mandatory Extractive Sector Transparency Measures Act payments across Arctic operators."),
    ("hbca-longitudinal-equity-tracing", "Reconstruct multi-century land, dividend, credit, and M&A lineages from 1670 HBC Charter through 2025 CCAA."),
    ("atip-foia-request-drafting", "Draft targeted Access to Information Act (Canada), UK FOI, and US FOIA requests scoped to LAC RG10/15/22/29/85 and NARA."),
    ("e-number-surname-cross-indexing", "Cross-reference Inuit E-/W-number identification discs with Project Surname records for lawful genealogical/archival tracing."),
    ("cerd-ewuap-urgent-submission-drafting", "Draft UN CERD Early Warning & Urgent Action submissions referencing ICERD Art. 5 and General Recommendation XXIII."),
    ("iachr-american-declaration-petitioning", "Prepare IACHR admissibility and precautionary-measure outlines under the American Declaration (accounting for non-ratified ACHR)."),
    ("iccpr-icescr-shadow-report-assembly", "Compile treaty-body shadow reports under ICCPR Arts. 1/27 and ICESCR Arts. 1/11/12/15."),
    ("arsiwa-continuing-wrong-analysis", "Structure ARSIWA Art. 14(2) continuing wrongful act and Arts. 31-38 reparation analyses separating historic vs. ongoing harm."),
    ("genocide-convention-element-gating", "Distinguish TRC cultural genocide, MMIWG structural findings, and ICJ dolus specialis proof thresholds."),
    ("mcgill-guide-citation-verification", "Audit Canadian statutory and SCC/FC/ONSC citations under McGill Guide conventions against local primary PDFs."),
    ("defamation-and-formal-register-scrub", "Ensure pleadings/dossiers maintain strictly formal legal register with zero defamatory or extra-legal rhetorical claims."),
    ("fcsi-contaminated-sites-extraction", "Extract Nunavut/Arctic federal contaminated-site counts, toxin profiles, and Public Accounts liabilities."),
    ("nutrition-north-subsidy-tracing", "Track per-kg air-freight food subsidies paid to Arctic retailers (North West Company Inc. / Northern / NorthMart)."),
    ("metis-scrip-rg15-fraud-auditing", "Structure LAC RG15 affidavit audits identifying forged powers of attorney, speculator discounting, and bank financing."),
    ("s91-24-parity-mapping", "Cross-link Re Eskimos [1939] (Inuit) and Daniels 2016 (Métis) to defeat federal-provincial cost-shifting defenses."),
    ("inuit-nunangat-policy-compliance-check", "Compare proposed federal statutes/orders against the 2022 Inuit Nunangat Policy and UNDA Action Plan."),
    ("rjr-macdonald-injunction-drafting", "Apply the 3-part RJR-MacDonald test (serious issue, irreparable harm, balance of convenience) to fast-tracked northern permits."),
    ("rule-334-16-class-cert-framing", "Map Federal Court Rule 334.16 class-certification criteria, subclasses, and common issues."),
    ("non-party-production-subpoena-scoping", "Draft tailored non-party production schedules targeting corporate, bank, church, and archival custodians."),
    ("bidirectional-graph-parity-audit", "Verify undirected linked_vectors symmetry, zero duplicate IDs, zero dangling refs, and dynamic SHA-256 sync."),
    ("sha256-manifest-and-lf-verification", "Generate FIPS 180-4 SHA-256 manifests compatible with `sha256sum -c --strict` and enforce Unix LF line endings."),
]

DATASETS = [
    ("canadian-parliamentary-statutes", "Parliament of Canada LEGISinfo, Hansard, Senate APPA, Justice Laws Canada, Canada Gazette"),
    ("imperial-ecclesiastical-archives", "UK National Archives (1670/1769/1880), Vatican Apostolic Archive (1452/1455/1493/1537/2023), Moravian/Oblate/Anglican"),
    ("canadian-federal-archives-lac", "Library and Archives Canada RG10 (Indian Affairs), RG15 (Scrip), RG22/RG85 (Northern Affairs), RG29 (Health/C.D. Howe)"),
    ("corporate-insolvency-estma", "NRCan ESTMA filings, SEDAR+, ONSC Commercial List (HBC 2025, Baffinland 2026), FTI/A&M monitors, Nutrition North"),
    ("indigenous-inquiries-oral-history", "NCTR, QTC (Achieving Saimaqatigiingniq), RCAP (1994/1996), TRC (2015), MMIWG (2019), Makivvik, ITK, NTI"),
    ("environmental-military-remediation", "TBS FCSI, Giant Mine, DND DEW Line/NWS, US NARA USAF records, NIRB/NPC/NWB public registries"),
]

def main():
    # Agents
    agent_entries = []
    for aid, scope, sfams in AGENTS:
        obj = {
            "id": aid,
            "campaign": "turtle-island-ca-nu-nunavut-inuit-master-litigation",
            "status": "ACTIVE_SCAFFOLD",
            "scope": scope,
            "source_families": sfams,
            "guardrails": ["NO_FABRICATION", "NO_VERIFIED_WITHOUT_LOCAL_HASHED_ARTIFACT_AND_COUNSEL_SIGNOFF", "INV-QUOTA-01_NO_AUTONOMOUS_SUBAGENTS"],
            "generated_at": GEN_ISO,
        }
        write_yaml(f"agents/{aid}.yaml", obj)
        agent_entries.append({"id": aid, "status": "ACTIVE_SCAFFOLD", "scope": scope, "source_families": sfams})
    write_yaml("agents/agent-registry.yaml", {
        "campaign": "turtle-island-ca-nu-nunavut-inuit-master-litigation",
        "generated_at": GEN_ISO,
        "total_agents": len(agent_entries),
        "note": "ACTIVE_SCAFFOLD lanes only — not autonomous deployed bots (INV-QUOTA-01 compliant).",
        "agents": agent_entries,
    })

    # Skills
    skill_entries = []
    for sid, desc in SKILLS:
        obj = {
            "id": sid,
            "campaign": "turtle-island-ca-nu-nunavut-inuit-master-litigation",
            "status": "ACTIVE_SCAFFOLD",
            "description": desc,
            "review_gate": "Phase H qualified Canadian counsel required before external reliance.",
            "generated_at": GEN_ISO,
        }
        write_yaml(f"skills/{sid}.yaml", obj)
        skill_entries.append({"id": sid, "status": "ACTIVE_SCAFFOLD", "description": desc})
    write_yaml("skills/skill-registry.yaml", {
        "campaign": "turtle-island-ca-nu-nunavut-inuit-master-litigation",
        "generated_at": GEN_ISO,
        "total_skills": len(skill_entries),
        "skills": skill_entries,
    })

    # Datasets
    ds_entries = []
    for did, desc in DATASETS:
        write_yaml(f"datasets/{did}.yaml", {"id": did, "description": desc, "status": "ACTIVE_SCAFFOLD", "generated_at": GEN_ISO})
        ds_entries.append({"id": did, "description": desc, "status": "ACTIVE_SCAFFOLD"})
    write_yaml("datasets/dataset-registry.yaml", {"campaign": "turtle-island-ca-nu-nunavut-inuit-master-litigation", "total_datasets": len(ds_entries), "datasets": ds_entries})

    # Rules
    write_yaml("rules/ethical-guardrails.yaml", {
        "ethical_guardrails": {
            "principles": [
                "Evidentiary Integrity: Zero fabricated citations, docket numbers, archival IDs, quotes, dollar totals, or hashes.",
                "Status Discipline: Web captures = PUBLIC_CAPTURE_UNAUTHENTICATED; uncaptured claims = PENDING_PRIMARY_SOURCE; VERIFIED requires hashed local artifact + counsel sign-off.",
                "Community Sovereignty: Respect Inuit Qaujimajatuqangit, Métis self-determination, trauma-informed testimony, and non-conflation of Inuit, First Nations, and Métis rights.",
                "Formal Register: Strictly formal legal phrasing in pleadings, briefs, dossiers, and tribunal submissions; no defamation or extra-legal rhetoric.",
                "Anti-Spoliation & Safe Retention: Preserve all versions and backups; never permanently delete repository records.",
            ]
        }
    })
    write_yaml("rules/engagement-rules.yaml", {
        "engagement_rules": {
            "jurisdiction_scope": "Canada (offending-nation dimension per Naming Contract v2); US/Denmark noted solely as cross-refs.",
            "counsel_gate": "All instruments in 01-07 are DRAFT_FOR_QUALIFIED_CANADIAN_COUNSEL_REVIEW and NOT filed or legal advice.",
            "anti_bot_policy": "No CAPTCHA/turnstile/403 bypasses during archival capture; record blocked sources honestly.",
        }
    })
    write_yaml("rules/escalation-protocols.yaml", {
        "escalation_protocols": {
            "tier_3_user_direct": "GitHub repo publicity changes, license changes, force-pushes, deletions require TRIPLE AUTHORIZATION (3 separate direct user messages).",
            "account_separation": "GRA repos push ONLY with GlobalRestitutionAlliance credentials; zero tokens in remote URLs.",
            "legal_escalation": "Halt external filing or press assertion until qualified Canadian counsel signs LEGAL_ACCURACY_REVIEW_CHECKLIST.md.",
        }
    })

    # Templates
    templates = [
        ("canadian-statement-of-claim", "Federal Court / Superior Court Statement of Claim (Canadian civil/constitutional pleading)"),
        ("judicial-review-application", "Federal Court Rule 300 Notice of Application (Judicial Review of executive/regulatory decisions)"),
        ("discovery-production-matrix", "ATIP / FOIA / Non-Party Subpoena production matrix"),
        ("international-petition-iachr-un", "UN CERD EWUAP / IACHR / ICCPR-ICESCR submission shell"),
        ("expert-historian-affidavit", "Delgamuukw-compliant Elder / Expert Historian affidavit framework"),
        ("memorandum-of-law", "Canadian constitutional/treaty memorandum of law (McGill Guide format)"),
    ]
    for tid, desc in templates:
        write_yaml(f"templates/{tid}.yaml", {"id": tid, "description": desc, "status": "ACTIVE_SCAFFOLD", "banner": "DRAFT FOR QUALIFIED CANADIAN COUNSEL REVIEW — NOT LEGAL ADVICE"})
    write_yaml("templates/template-registry.yaml", {"total_templates": len(templates), "templates": [{"id": t[0], "description": t[1]} for t in templates]})

    # Tools registry
    tools = [
        ("harvest_primary_sources.py", "Phase F polite HTTP public-source harvester with FIPS 180-4 SHA-256 sidecars"),
        ("build_nunavut_framework.py", "Deterministic generator for vector shards, timeline, actor matrix, 12 sector crosswalks & retroactive vein"),
        ("build_antigravity_suite.py", "Generator for .antigravity agents, skills, datasets, rules, templates, workflows"),
        ("build_litigation_packages.py", "Generator for formal MD + DOCX litigation drafts (01-07)"),
        ("build_c39_rebuttal_compendium.py", "Generator for 18-point Bill C-39 (S.C. 2026, c. 36) Inuit Defense & Rebuttal Compendium (MD + DOCX)"),
        ("build_cuba_parity_web_and_matrices.py", "Generator for Master_<N>_Vector_Leverage_Action_Matrix, Master_Timeline_Matrix_Web.{json,html}, and 34+ granular sub-sector crosswalks"),
        ("audit_completeness.py", "10-point Vector/Node & Evidentiary Doctrine audit gate"),
        ("generate_sha256_manifest.py", "FIPS 180-4 SHA-256 manifest builder (sha256sum -c --strict compatible)"),
    ]
    write_yaml("tools/tool-registry.yaml", {"total_tools": len(tools), "tools": [{"file": t[0], "purpose": t[1]} for t in tools]})

    # Workflows
    workflows = [
        ("full-continuum-sweep", "Retroactive anchor vein (Bill C-39 -> earliest European colonization involving Inuit [1771/1719/1670/1606-1620/1576-1578/1530s/1501] -> 1452/1000 CE) + horizontal branching"),
        ("phase-f-evidence-harvest", "Capture public statutes, parliamentary records, court dockets, ESTMA, FCSI & sidecars"),
        ("phase-g-citation-gate", "Verify citations against local hashed PDFs; flag unresolved citations explicitly"),
        ("phase-h-counsel-review", "Qualified Canadian counsel checklist sign-off before any external reliance"),
        ("red-team-audit", "Adversarial stress-test (Mikisew 2018, NLCA Art. 2.7.1, settlement releases, limitations, CCAA)"),
    ]
    for wid, desc in workflows:
        write_yaml(f"workflows/{wid}.yaml", {"id": wid, "description": desc, "status": "ACTIVE_SCAFFOLD", "generated_at": GEN_ISO})
    write_yaml("workflows/workflow-registry.yaml", {"total_workflows": len(workflows), "workflows": [{"id": w[0], "description": w[1]} for w in workflows]})

    print(f"ANTIGRAVITY SUITE BUILT: {len(AGENTS)} agents, {len(SKILLS)} skills, {len(DATASETS)} datasets, 3 rules, {len(templates)} templates, {len(tools)} tools, {len(workflows)} workflows.")

if __name__ == "__main__":
    main()
