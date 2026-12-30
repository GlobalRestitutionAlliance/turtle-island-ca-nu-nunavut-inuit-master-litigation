#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cuba-Baseline Parity Generator for turtle-island-ca-nu-nunavut-inuit-master-litigation:
  1. 00_Master_Knowledge_Base/Master_2393_Vector_Leverage_Action_Matrix.{csv,md}
     (matching Cuba Master_1984_Vector_Leverage_Action_Matrix schema)
  2. 00_Master_Knowledge_Base/Master_Timeline_Matrix_Web.{json,html}
     (100% offline self-contained interactive timeline & actor matrix explorer)
  3. 30+ granular sub-sector Crosswalk CSV + MD dashboards (bringing total >43 crosswalks!)
Strict Unix LF (\n). Zero external CDN links. Zero fabricated facts.
"""
import csv, html, json, pathlib, re
from collections import Counter
import yaml

REPO = pathlib.Path(__file__).resolve().parents[2]
VEC_DIR = REPO / ".antigravity" / "knowledge" / "vector-index"
KB_DIR = REPO / "00_Master_Knowledge_Base"
GEN_DATE = "2026-12-30"

def write_lf(p: pathlib.Path, txt: str):
    p.write_text(txt.replace("\r\n", "\n"), encoding="utf-8", newline="\n")

def load_all_vectors():
    vecs = []
    for yf in sorted(VEC_DIR.glob("vectors-*.yaml")):
        doc = yaml.safe_load(yf.read_text(encoding="utf-8"))
        for v in doc["vector_index"]["vectors"]:
            vecs.append(v)
    vecs.sort(key=lambda x: (x["year_start"], x["vector_id"]))
    return vecs

def map_claim_theory(v):
    cat = v["category"]
    sec = v["sector"]
    if "Statutory Clause (Bill C-39" in cat: return "S35_NLCA_PARAMOUNTCY_AND_FCA_JR"
    if "Statutory Clause (Bill C-5" in cat: return "PRECURSOR_FAST_TRACK_ULTRA_VIRES"
    if "NLCA" in cat: return "S35_3_MODERN_TREATY_BREACH_SPARROW"
    if "Devolution" in cat and "Permit" in cat: return "REDWATER_RECLAMATION_SECURITY_AUDIT"
    if "Devolution" in cat: return "PRE_TRANSFER_CROWN_GOOD_FAITH_DUTY"
    if "IRSSA" in cat: return "RELEASE_BAR_SCOPE_AND_EXCLUSION_TRIAGE"
    if "Federal Contaminated Site" in cat: return "FCSAP_REDWATER_CUMULATIVE_LIABILITY"
    if "DEW Line" in cat: return "COLD_WAR_TRANSBOUNDARY_REMEDIATION"
    if "TB Sanatorium" in cat: return "FIDUCIARY_MEDICAL_SEPARATION_NANILAVUT"
    if "Community Node" in cat: return "ICESCR_ART11_CUMULATIVE_PARITY"
    if "Parliamentary" in cat: return "LEGISLATIVE_HISTORY_BAD_FAITH_CONTEXT"
    if sec == "HBC_Corporate_Succession": return "NEMO_DAT_356YR_CORPORATE_LINEAGE"
    if sec == "Arctic_Mining_CCAA": return "CCAA_REDWATER_SUPERPRIORITY_ESTMA"
    if sec == "Financial_Web": return "FOLLOW_THE_MONEY_BENEFACTOR_INTERLOCK"
    if sec == "International_HR": return "UNDRIP_CERD_IACHR_ARSIWA_ART14"
    return "HISTORICAL_CONTINUUM_FIDUCIARY_CLAIM"

def map_foia_target(v):
    cat = v["category"]
    name = v["vector_name"]
    if "FCSI" in name and "(DND)" in name or "DEW Line" in cat: return "DND_ATIP / US_NARA_FOIA / CIA_CREST"
    if "(RCM)" in name: return "RCMP_ATIP / LAC_RG18"
    if "(NOR)" in name: return "CIRNAC_ATIP / LAC_RG22_RG85"
    if "(MOT)" in name or "(DFO)" in name: return "TC_DFO_ATIP / CCG_Logs"
    if "(DOE)" in name: return "ECCC_ATIP / Polar_Data_Catalogue"
    if "TB Sanatorium" in cat: return "LAC_RG29 / ITK_Nanilavut"
    if "Statutory Clause" in cat or "Parliamentary" in cat: return "Canada_Gazette_PtII / PCO_OIC_Registry / Lobbying_Registry"
    if "Devolution" in cat: return "CIRNAC_Devolution_Files / NWB_NIRB"
    if "NLCA" in cat: return "NTI_Implementation_Files / CIRNAC"
    if "IRSSA" in cat: return "NCTR / Settlement_Admin_Archives"
    return "LAC_RG10_RG13_RG15_RG85 / HBCA / UK_TNA / Vatican"

def map_draft_ref(v):
    sec = v["sector"]
    if sec == "Bill_C39_FastTrack": return "01_Pleadings_and_Complaints/01_Draft_JR_FCA + 04_Motions_and_Briefs/06_Compendium + 04_Motions_and_Briefs/07_Addendum"
    if sec == "Arctic_Mining_CCAA": return "01_Pleadings_and_Complaints/04_Baffinland_CCAA + 09_Enforcement_and_Restitution/03_Liability_CSV"
    if sec == "Contaminated_Sites": return "09_Enforcement_and_Restitution/01_Remediation_Trust + 09_Enforcement_and_Restitution/03_Liability_CSV"
    if sec in ("Forced_Relocations", "Residential_Schools"): return "01_Pleadings_and_Complaints/02_Statement_of_Claim + 01_Pleadings_and_Complaints/05_Class_Action"
    if sec == "Cold_War_NORAD": return "02_Discovery_and_Evidentiary/01_ATIP_FOIA_Plan + 09_Enforcement_and_Restitution/03_Liability_CSV"
    if sec == "Modern_Treaties": return "04_Motions_and_Briefs/01_Memo_C39 + 04_Motions_and_Briefs/05_Claim_Elements_Chart"
    if sec == "Financial_Web" or sec == "HBC_Corporate_Succession": return "02_Discovery_and_Evidentiary/02_Subpoena_Schedule + 09_Enforcement_and_Restitution/02_ESG_Investor"
    if sec == "International_HR": return "05_International_Tribunals/01_CERD..04_ICCPR_ICESCR"
    return "01_Pleadings_and_Complaints/02_Statement_of_Claim + 05_Red_Team/01_Audit"

def map_priority(v):
    if v["significance"] == "CRITICAL": return "P1"
    if v["significance"] == "HIGH": return "P2"
    return "P3"

def main():
    vecs = load_all_vectors()
    n = len(vecs)
    print(f"LOADED {n} vectors from {VEC_DIR}")

    # 1. Master_<N>_Vector_Leverage_Action_Matrix.{csv,md}
    lev_csv = KB_DIR / f"Master_{n}_Vector_Leverage_Action_Matrix.csv"
    lev_md = KB_DIR / f"Master_{n}_Vector_Leverage_Action_Matrix.md"
    p_cnt = Counter()
    t_cnt = Counter()
    with lev_csv.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["vector_id", "historical_date", "status", "priority", "claim_theory", "foia_target", "leverage_action", "draft_ref", "vector_name"])
        for v in vecs:
            pr = map_priority(v)
            ct = map_claim_theory(v)
            ft = map_foia_target(v)
            dr = map_draft_ref(v)
            p_cnt[pr] += 1; t_cnt[ct] += 1
            action = f"{'VERIFY_PRIMARY_HASHED' if v.get('sha256_hash') else 'CAPTURE_PRIMARY'} + ATIP/FOIA({ft.split(' ')[0]}) + MAP_TO({dr.split('+')[0].strip()})"
            w.writerow([v["vector_id"], v["historical_date"], v["status"], pr, ct, ft, action, dr, v["vector_name"]])
    md_lines = [
        f"# Master {n}-Vector Leverage & Action Matrix — Inuit (Nunavut & Inuit Nunangat) — Canada",
        "",
        f"**Generated:** {GEN_DATE} | **CSV Twin:** [`{lev_csv.name}`]({lev_csv.name}) | **Parity Target:** Cuba `Master_1984_Vector_Leverage_Action_Matrix.csv`",
        "",
        f"| Priority | Vectors | Share |",
        f"| :---: | :---: | :---: |",
    ]
    for p in ("P1", "P2", "P3"):
        md_lines.append(f"| **{p}** | {p_cnt[p]} | {p_cnt[p]*100/n:.1f}% |")
    md_lines += ["", "## Claim-Theory Distribution", "", "| Claim Theory | Vectors |", "| :--- | :---: |"]
    for k, c in t_cnt.most_common():
        md_lines.append(f"| `{k}` | {c} |")
    write_lf(lev_md, "\n".join(md_lines) + "\n")
    print(f"WROTE {lev_csv.name} ({lev_csv.stat().st_size:,} B) + {lev_md.name}")

    # 2. Granular Sub-Sector Crosswalks (34 focused slices -> 13 + 34 = 47 total!)
    SLICES = [
        ("FCSI_NOR_CIRNAC", "TBS FCSI — CIRNAC / Northern Affairs Nunavut Sites (NOR)", lambda v: v["category"] == "Federal Contaminated Site (NOR)"),
        ("FCSI_DND_Defence", "TBS FCSI — National Defence Nunavut Sites (DND)", lambda v: v["category"] == "Federal Contaminated Site (DND)"),
        ("FCSI_RCMP", "TBS FCSI — RCMP Nunavut Sites (RCM)", lambda v: v["category"] == "Federal Contaminated Site (RCM)"),
        ("FCSI_DFO_CCG", "TBS FCSI — Fisheries, Oceans & Coast Guard Nunavut Sites (DFO)", lambda v: v["category"] == "Federal Contaminated Site (DFO)"),
        ("FCSI_MOT_Transport", "TBS FCSI — Transport Canada Nunavut Sites (MOT)", lambda v: v["category"] == "Federal Contaminated Site (MOT)"),
        ("FCSI_DOE_Environment", "TBS FCSI — Environment Canada Nunavut Sites (DOE)", lambda v: v["category"] == "Federal Contaminated Site (DOE)"),
        ("FCSI_CAP_SVC_RSN", "TBS FCSI — Parks Canada, PSPC & NRCan Nunavut Sites", lambda v: any(v["category"] == f"Federal Contaminated Site ({x})" for x in ("CAP","SVC","RSN"))),
        ("FCSI_Inuvialuit_NWT", "TBS FCSI — Inuvialuit / NWT Sites (>=67.5°N)", lambda v: "Inuvialuit / NWT" in v["category"]),
        ("FCSI_Nunavik_QC", "TBS FCSI — Nunavik / QC Sites (>=55°N)", lambda v: "Nunavik / QC" in v["category"]),
        ("FCSI_Nunatsiavut_NL", "TBS FCSI — Nunatsiavut / Labrador Sites (>=54°N)", lambda v: "Nunatsiavut / Labrador" in v["category"]),
        ("FCSI_HighExp_1MPlus", "TBS FCSI — Sites with Expenditure >= $1M (Snapshot)", lambda v: "Federal Contaminated Site" in v["category"] and bool(re.search(r"Sum=`\\\$[1-9]\d{0,2},\d{3},\d{3}|Sum=`\\\$[1-9]\d{1,},\d{3},\d{3}", v["follow_the_money"]))),
        ("SC2026_c36_Div1_IAA", "Bill C-39 (S.C. 2026, c. 36) — Part 1 Div. 1 (IAA, ss. 2–93)", lambda v: "Statutory Clause (Bill C-39" in v["category"] and "Impact Assessment" in v["vector_name"]),
        ("SC2026_c36_Div2_BCA", "Bill C-39 (S.C. 2026, c. 36) — Part 1 Div. 2 (Building Canada Act)", lambda v: "Statutory Clause (Bill C-39" in v["category"] and "Building Canada" in v["vector_name"]),
        ("SC2026_c36_Div3_CER", "Bill C-39 (S.C. 2026, c. 36) — Part 1 Div. 3 (CER Act)", lambda v: "Statutory Clause (Bill C-39" in v["category"] and "Energy Regulator" in v["vector_name"]),
        ("SC2026_c36_Env_Divs4to7", "Bill C-39 — Part 1 Divs. 4–7 (CNWA, CEPA, SARA, Fisheries)", lambda v: "Statutory Clause (Bill C-39" in v["category"] and any(k in v["vector_name"] for k in ("Navigable","Environmental Protection","Species at Risk","Fisheries"))),
        ("SC2026_c36_Part2_Transport", "Bill C-39 — Part 2 (Transport, Marine, Ports & Digital Trade)", lambda v: "Statutory Clause (Bill C-39" in v["category"] and any(k in v["vector_name"] for k in ("Transport","Marine","Coasting","Shipping","Bridges","Digital Trade"))),
        ("SC2026_c36_Part3_Labour", "Bill C-39 — Part 3 (Canada Labour Code & WEPPA)", lambda v: "Statutory Clause (Bill C-39" in v["category"] and any(k in v["vector_name"] for k in ("Labour","Wage Earner"))),
        ("SC2026_c36_Critical_Traps", "Bill C-39 — CRITICAL Clauses (SIA, FCA, Sched. 5, s. 108/119)", lambda v: "Statutory Clause (Bill C-39" in v["category"] and v["significance"] == "CRITICAL"),
        ("SC2025_c2_Bill_C5", "Bill C-5 (S.C. 2025, c. 2) — All Statutory Clauses", lambda v: "Bill C-5" in v["category"]),
        ("Bill_C39_RollCall_Votes", "Bill C-39 — Parliamentary Roll-Call Divisions & Nunavut Votes", lambda v: v["category"] == "Parliamentary Recorded Division"),
        ("NLCA_Articles_1_42", "NLCA (1993) — All 42 Constitutionalized Articles", lambda v: v["category"] == "Modern Treaty Article (NLCA)"),
        ("NLCA_All_Parts", "NLCA (1993) — All 244 Operational Treaty Parts", lambda v: v["category"] == "Modern Treaty Part (NLCA)"),
        ("NLCA_CoMgmt_IPGs", "NLCA (1993) — Arts. 5, 11, 12, 13 (Wildlife & IPG Co-Management)", lambda v: "NLCA" in v["vector_name"] and any(re.search(rf"Art(?:icle)?\.?\s+{a}\b", v["vector_name"]) for a in (5,11,12,13))),
        ("NLCA_Econ_Emp_Royalty", "NLCA (1993) — Arts. 23, 24, 25 (Employment, Contracting & Royalties)", lambda v: "NLCA" in v["vector_name"] and any(re.search(rf"Art(?:icle)?\.?\s+{a}\b", v["vector_name"]) for a in (23,24,25))),
        ("Devolution_Chapters", "Nunavut Devolution (2024) — 13 Agreement Chapters", lambda v: v["category"] == "Devolution Agreement Chapter"),
        ("Devolution_Permits_NoSec", "Nunavut Devolution (2024) — CIRNAC Permits w/ NO Security Held", lambda v: v["category"] == "CIRNAC Transferred Land-Use Permit" and "No Security Held" in v["description"]),
        ("Devolution_Permits_All", "Nunavut Devolution (2024) — All 69 Transferred CIRNAC Permits", lambda v: v["category"] == "CIRNAC Transferred Land-Use Permit"),
        ("IRSSA_Articles_1_18", "IRSSA (May 8, 2006) — All 18 Settlement Articles", lambda v: "IRSSA" in v["category"]),
        ("McLean_ScheduleK_DaySchools", "McLean v. Canada (2019 FC 1074) Schedule K — 44 Inuit-Region Day Schools", lambda v: v["category"] == "Federal Indian Day School (Schedule K)"),
        ("HBC_Trading_Posts", "HBC Historic Arctic & Rupert's Land Posts (38 Posts)", lambda v: v["category"] == "HBC Trading Post"),
        ("RCMP_Arctic_Detachments", "RCMP Arctic Detachments (25 Detachments)", lambda v: v["category"] == "RCMP Arctic Detachment"),
        ("Inuit_IPG_Governance", "Inuit Governance Bodies, IPGs & Public Utilities (20 Nodes)", lambda v: v["category"] == "Inuit Institution / IPG Node"),
        ("Major_Arctic_Projects", "Major Arctic Resource, Energy & Infrastructure Projects (20 Nodes)", lambda v: v["category"] == "Major Arctic Project / Corridor"),
        ("Arctic_Logistics_SupplyChain", "Arctic Aviation, Sealift, Fuel & Logistics Firms (15 Nodes)", lambda v: v["category"] == "Arctic Supply-Chain / Logistics Firm"),
        ("Speculative_Research_Leads", "Investigative Hypotheses & Speculative Leads (NOT Alleged Facts)", lambda v: v["category"] == "SPECULATIVE_RESEARCH_LEAD"),
        ("Inuit_Comm_Nunavut", "Inuit Nunangat Communities — 25 Nunavut Settlements", lambda v: v["category"] == "Inuit Community Node" and "Nunavut /" in v["vector_name"]),
        ("Inuit_Comm_Nunavik_IFA_NL", "Inuit Nunangat Communities — Nunavik, Inuvialuit & Nunatsiavut", lambda v: v["category"] == "Inuit Community Node" and "Nunavut /" not in v["vector_name"]),
        ("DEW_Line_NWS_CFS", "DEW Line, North Warning System, CFS Alert & JAWS Stations", lambda v: v["category"] == "DEW Line / NWS / CFS Station"),
        ("TB_Sanatoria_Patrols", "TB Sanatoria, Segregated Hospitals & Arctic Patrol Vessels", lambda v: v["category"] == "TB Sanatorium / Patrol Vessel"),
        ("Pre1867_First_Colonization", "Pre-1867 Inuit Contact, Discovery Bulls & Imperial Lineage", lambda v: v["year_start"] < 1867),
        ("Public_Captured_Hashed", "All Locally Hashed Vectors (PUBLIC_CAPTURE_UNAUTHENTICATED)", lambda v: bool(v.get("sha256_hash"))),
    ]
    cw_built = 0
    idx_lines = [f"# Granular Sub-Sector Crosswalk Index ({len(SLICES)} Slices + 13 Core Sectors = {len(SLICES)+13} Total)", ""]
    idx_lines.append("| Sub-Sector Crosswalk | Vectors | CSV | Dashboard |")
    idx_lines.append("| :--- | :---: | :--- | :--- |")
    for skey, stitle, pred in SLICES:
        items = [v for v in vecs if pred(v)]
        if not items:
            continue
        cn = f"Master_{skey}_Crosswalk_Matrix.csv"
        mn = f"Master_{skey}_Crosswalk_Dashboard.md"
        with (KB_DIR / cn).open("w", encoding="utf-8", newline="\n") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["vector_id", "year_start", "year_end", "vector_name", "category", "significance", "status", "source_artifact_id", "sha256_hash", "linked_vectors"])
            for it in items:
                w.writerow([it["vector_id"], it["year_start"], it["year_end"], it["vector_name"], it["category"], it["significance"], it["status"], it.get("source_artifact_id") or "", it.get("sha256_hash") or "", ";".join(it["linked_vectors"])])
        dl = [f"# {stitle}", "", f"**Generated:** {GEN_DATE} | **Vectors:** **{len(items)}** | **CSV:** [`{cn}`]({cn})", "", "| ID | Years | Name | Sig | Status | Artifact |", "| :--- | :---: | :--- | :---: | :--- | :--- |"]
        for it in items[:250]:
            dl.append(f"| `{it['vector_id']}` | {it['year_start']}–{it['year_end']} | {it['vector_name'].replace('|','/')} | {it['significance']} | `{it['status']}` | `{it.get('source_artifact_id') or '—'}` |")
        if len(items) > 250:
            dl.append(f"\n*({len(items)-250} additional rows in `{cn}`)*")
        write_lf(KB_DIR / mn, "\n".join(dl) + "\n")
        idx_lines.append(f"| {stitle} | **{len(items)}** | [`{cn}`]({cn}) | [`{mn}`]({mn}) |")
        cw_built += 1
    write_lf(KB_DIR / "Master_Granular_Crosswalk_Index.md", "\n".join(idx_lines) + "\n")
    print(f"WROTE {cw_built} granular sub-sector crosswalks (CSV + MD) -> total={cw_built+13}")

    # 3. Master_Timeline_Matrix_Web.{json,html} (Cuba-parity schema!)
    ent_map = {}
    for v in vecs:
        for a in v.get("actors_and_roles", []):
            en = a["name"]
            if en not in ent_map:
                ent_map[en] = {"name": en, "cat": a.get("category",""), "tier": v.get("traceability_tier", 2), "mentions": 0, "vids": [], "ymin": v["year_start"], "ymax": v["year_end"]}
            em = ent_map[en]
            em["mentions"] += 1
            if len(em["vids"]) < 200:
                em["vids"].append(v["vector_id"])
            em["ymin"] = min(em["ymin"], v["year_start"])
            em["ymax"] = max(em["ymax"], v["year_end"])
    entities = sorted([{"name": e["name"], "cat": e["cat"], "tier": e["tier"], "method": "actor_matrix", "mentions": e["mentions"], "vids": e["vids"], "span": f"{e['ymin']}–{e['ymax']}"} for e in ent_map.values()], key=lambda x: (-x["mentions"], x["name"]))
    web_vectors = []
    for v in vecs:
        web_vectors.append({
            "id": v["vector_id"], "name": v["vector_name"], "year": v["year_start"],
            "date": v["historical_date"], "era": v["era"], "sector": v["sector"],
            "category": v["category"], "sig": v["significance"], "status": v["status"],
            "desc": v["description"][:700], "primary": v.get("primary_source","")[:160],
            "cite": v.get("citation","")[:220], "fre": v.get("evidence_hook","")[:180],
            "ftm": v.get("follow_the_money","")[:240],
            "src": v.get("source_artifact_id") or "", "sha256": (v.get("sha256_hash") or "")[:16],
            "links": v["linked_vectors"][:20],
        })
    web_data = {
        "meta": {
            "campaign": "turtle-island-ca-nu-nunavut-inuit-master-litigation",
            "title": "Inuit (Nunavut & Inuit Nunangat) — Canada Master Litigation Timeline & Actor Matrix Web (1000–2027 CE)",
            "generated": GEN_DATE,
            "total_vectors": len(web_vectors),
            "total_entities": len(entities),
            "hash_linked_vectors": sum(1 for v in vecs if v.get("sha256_hash")),
            "status_doctrine": "NO_VERIFIED_WITHOUT_LOCAL_HASHED_ARTIFACT_AND_COUNSEL_SIGNOFF",
            "offending_nation": "Canada",
        },
        "vectors": web_vectors,
        "entities": entities,
    }
    web_json = KB_DIR / "Master_Timeline_Matrix_Web.json"
    j_str = json.dumps(web_data, ensure_ascii=False)
    write_lf(web_json, j_str)

    # Escape </script> inside embedded JSON safely
    safe_json = j_str.replace("</script>", "<\\/script>").replace("<!--", "<\\!--")
    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Inuit Nunangat — Canada Master Litigation Timeline &amp; Actor Matrix ({len(web_vectors)} Vectors)</title>
<style>
:root {{
  --bg:#0d1014; --surface:#151a22; --surface2:#1c232e; --border:#2a3442;
  --text:#e6ebf2; --muted:#97a5b8; --accent:#5ba4cf; --ok:#4db380;
  --warn:#d69e36; --crit:#d95b5b; --mono:ui-monospace,SFMono-Regular,Consolas,monospace;
}}
* {{ box-sizing:border-box; }}
body {{ margin:0; font-family:Inter,system-ui,-apple-system,Segoe UI,sans-serif; background:var(--bg); color:var(--text); font-size:13px; line-height:1.45; }}
header {{ padding:16px 22px; border-bottom:1px solid var(--border); background:var(--surface); display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; }}
header h1 {{ margin:0; font-size:16px; font-weight:600; letter-spacing:.01em; }}
.sub {{ color:var(--muted); font-size:12px; margin-top:2px; }}
.stats {{ display:flex; gap:14px; flex-wrap:wrap; }}
.stat {{ background:var(--surface2); border:1px solid var(--border); padding:6px 10px; border-radius:4px; font-family:var(--mono); font-size:11px; }}
.stat b {{ color:var(--accent); font-size:13px; margin-right:4px; }}
.controls {{ padding:10px 22px; background:var(--surface); border-bottom:1px solid var(--border); display:flex; gap:8px; flex-wrap:wrap; align-items:center; position:sticky; top:0; z-index:10; }}
input,select,button {{ background:var(--bg); color:var(--text); border:1px solid var(--border); border-radius:4px; padding:6px 9px; font-size:12px; }}
input {{ min-width:240px; flex:1; }}
button.tab {{ cursor:pointer; font-weight:500; }}
button.tab.active {{ background:var(--accent); color:#0b1016; border-color:var(--accent); }}
main {{ display:grid; grid-template-columns:1fr 390px; min-height:calc(100vh - 130px); }}
@media (max-width:960px) {{ main {{ grid-template-columns:1fr; }} }}
.list {{ padding:0; overflow:auto; max-height:calc(100vh - 125px); }}
table {{ width:100%; border-collapse:collapse; }}
th,td {{ text-align:left; padding:7px 10px; border-bottom:1px solid var(--border); vertical-align:top; }}
th {{ position:sticky; top:0; background:var(--surface2); font-size:11px; color:var(--muted); text-transform:uppercase; letter-spacing:.04em; z-index:2; }}
tr.row {{ cursor:pointer; }}
tr.row:hover, tr.row.sel {{ background:rgba(91,164,207,0.12); }}
.mono {{ font-family:var(--mono); font-size:11px; color:var(--accent); white-space:nowrap; }}
.badge {{ display:inline-block; padding:1px 6px; border-radius:3px; font-size:10px; font-family:var(--mono); border:1px solid var(--border); }}
.b-CRIT {{ color:var(--crit); border-color:var(--crit); }}
.b-HIGH {{ color:var(--warn); border-color:var(--warn); }}
.b-OK {{ color:var(--ok); border-color:var(--ok); }}
.b-PEND {{ color:var(--muted); }}
aside {{ border-left:1px solid var(--border); background:var(--surface); padding:16px 18px; overflow:auto; max-height:calc(100vh - 125px); }}
aside h2 {{ margin:0 0 8px 0; font-size:14px; }}
.kv {{ margin:8px 0; }}
.kv label {{ display:block; font-size:10px; text-transform:uppercase; letter-spacing:.05em; color:var(--muted); margin-bottom:2px; }}
.linkchip {{ display:inline-block; margin:2px 4px 2px 0; padding:2px 6px; font-family:var(--mono); font-size:11px; background:var(--surface2); border:1px solid var(--border); border-radius:3px; color:var(--accent); cursor:pointer; }}
.pager {{ padding:8px 14px; color:var(--muted); font-size:11px; display:flex; gap:8px; align-items:center; border-top:1px solid var(--border); background:var(--surface); }}
</style>
</head>
<body>
<header>
  <div>
    <h1>Inuit (Nunavut &amp; Inuit Nunangat) — Canada Master Litigation Matrix</h1>
    <div class="sub">1000–2027 CE · Offending nation: Canada · DRAFT FOR QUALIFIED CANADIAN COUNSEL REVIEW (offline self-contained)</div>
  </div>
  <div class="stats">
    <div class="stat"><b>{len(web_vectors)}</b>vectors</div>
    <div class="stat"><b>{len(entities)}</b>actors</div>
    <div class="stat"><b>{web_data['meta']['hash_linked_vectors']}</b>hash-linked</div>
    <div class="stat"><b>0</b>VERIFIED</div>
  </div>
</header>
<div class="controls">
  <button class="tab active" id="tabV">Vectors ({len(web_vectors)})</button>
  <button class="tab" id="tabE">Actors ({len(entities)})</button>
  <input id="q" placeholder="Search ID, name, statute, FCSI site, community, citation…">
  <select id="fSec"><option value="">All Sectors</option></select>
  <select id="fSig"><option value="">All Sig</option><option>CRITICAL</option><option>HIGH</option><option>MEDIUM</option></select>
  <select id="fStat"><option value="">All Status</option><option>PUBLIC_CAPTURE_UNAUTHENTICATED</option><option>PENDING_PRIMARY_SOURCE</option></select>
  <span id="cnt" class="mono"></span>
</div>
<main>
  <div>
    <div class="list"><table id="tbl"></table></div>
    <div class="pager"><button id="prev">Prev</button><span id="pinfo"></span><button id="next">Next</button></div>
  </div>
  <aside id="detail"><p class="sub">Select any vector or actor row to inspect metadata, SHA-256 artifact link, follow-the-money notes, and graph links.</p></aside>
</main>
<script>
const DATA = {safe_json};
let mode = 'v', page = 0, PAGE = 150, filtered = DATA.vectors, selId = null;
const fSec = document.getElementById('fSec');
[...new Set(DATA.vectors.map(v => v.sector))].sort().forEach(s => {{
  const o = document.createElement('option'); o.value = s; o.textContent = s; fSec.appendChild(o);
}});
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
function applyFilter() {{
  const q = document.getElementById('q').value.trim().toLowerCase();
  const sec = fSec.value, sig = document.getElementById('fSig').value, st = document.getElementById('fStat').value;
  if (mode === 'v') {{
    filtered = DATA.vectors.filter(v => (!sec || v.sector===sec) && (!sig || v.sig===sig) && (!st || v.status===st) && (!q || (v.id+' '+v.name+' '+v.category+' '+v.desc+' '+v.cite+' '+v.src).toLowerCase().includes(q)));
  }} else {{
    filtered = DATA.entities.filter(e => !q || (e.name+' '+e.cat+' '+e.span).toLowerCase().includes(q));
  }}
  page = 0; render();
}}
function render() {{
  document.getElementById('cnt').textContent = filtered.length + ' match';
  const tbl = document.getElementById('tbl');
  const slice = filtered.slice(page*PAGE, (page+1)*PAGE);
  const pages = Math.max(1, Math.ceil(filtered.length / PAGE));
  document.getElementById('pinfo').textContent = `Page ${{page+1}} / ${{pages}}`;
  if (mode === 'v') {{
    tbl.innerHTML = '<thead><tr><th>ID</th><th>Year</th><th>Name</th><th>Sig</th><th>Status</th></tr></thead><tbody>' + slice.map(v => `<tr class="row ${{selId===v.id?'sel':''}}" onclick="showV('${{v.id}}')"><td class="mono">${{esc(v.id)}}</td><td class="mono">${{v.year}}</td><td>${{esc(v.name)}}<div class="sub">${{esc(v.sector)}} · ${{esc(v.category)}}</div></td><td><span class="badge ${{v.sig==='CRITICAL'?'b-CRIT':v.sig==='HIGH'?'b-HIGH':''}}">${{esc(v.sig)}}</span></td><td><span class="badge ${{v.status.startsWith('PUBLIC')?'b-OK':'b-PEND'}}">${{v.status.startsWith('PUBLIC')?'HASHED':'PENDING'}}</span></td></tr>`).join('') + '</tbody>';
  }} else {{
    tbl.innerHTML = '<thead><tr><th>Actor / Institution</th><th>Category</th><th>Span</th><th>Mentions</th></tr></thead><tbody>' + slice.map((e,idx) => `<tr class="row" onclick="showE(${{page*PAGE+idx}})"><td>${{esc(e.name)}}</td><td class="mono">${{esc(e.cat)}}</td><td class="mono">${{esc(e.span)}}</td><td class="mono">${{e.mentions}}</td></tr>`).join('') + '</tbody>';
  }}
}}
function showV(id) {{
  selId = id;
  const v = DATA.vectors.find(x => x.id === id); if (!v) return;
  document.getElementById('detail').innerHTML = `
    <div class="mono">${{esc(v.id)}} · ${{esc(v.date)}}</div>
    <h2>${{esc(v.name)}}</h2>
    <div class="kv"><label>Status / Local Artifact</label><span class="badge ${{v.status.startsWith('PUBLIC')?'b-OK':'b-PEND'}}">${{esc(v.status)}}</span> <span class="mono">${{esc(v.src || '—')}} ${{v.sha256 ? '('+esc(v.sha256)+'…)' : ''}}</span></div>
    <div class="kv"><label>Summary</label><div>${{esc(v.desc)}}</div></div>
    <div class="kv"><label>Follow the Money</label><div>${{esc(v.ftm)}}</div></div>
    <div class="kv"><label>Citation</label><div class="mono" style="white-space:normal">${{esc(v.cite)}}</div></div>
    <div class="kv"><label>Evidentiary Hook</label><div>${{esc(v.fre)}}</div></div>
    <div class="kv"><label>Linked Vectors (${{v.links.length}})</label><div>${{v.links.map(l => `<span class="linkchip" onclick="showV('${{l}}')">${{l}}</span>`).join('')}}</div></div>`;
  render();
}}
function showE(idx) {{
  const e = filtered[idx]; if (!e) return;
  document.getElementById('detail').innerHTML = `
    <div class="mono">${{esc(e.cat)}} · Span ${{esc(e.span)}}</div>
    <h2>${{esc(e.name)}}</h2>
    <div class="kv"><label>Mentions</label><b>${{e.mentions}}</b> vectors</div>
    <div class="kv"><label>Linked Vectors</label><div>${{e.vids.slice(0,120).map(l => `<span class="linkchip" onclick="mode='v';showV('${{l}}')">${{l}}</span>`).join('')}}</div></div>`;
}}
document.getElementById('q').oninput = applyFilter;
fSec.onchange = document.getElementById('fSig').onchange = document.getElementById('fStat').onchange = applyFilter;
document.getElementById('tabV').onclick = () => {{ mode='v'; tabV.classList.add('active'); tabE.classList.remove('active'); applyFilter(); }};
document.getElementById('tabE').onclick = () => {{ mode='e'; tabE.classList.add('active'); tabV.classList.remove('active'); applyFilter(); }};
document.getElementById('prev').onclick = () => {{ if (page>0) {{ page--; render(); }} }};
document.getElementById('next').onclick = () => {{ if ((page+1)*PAGE < filtered.length) {{ page++; render(); }} }};
render();
</script>
</body>
</html>
"""
    web_html = KB_DIR / "Master_Timeline_Matrix_Web.html"
    write_lf(web_html, html_doc)
    print(f"WROTE {web_json.name} ({web_json.stat().st_size:,} B) + {web_html.name} ({web_html.stat().st_size:,} B)")

if __name__ == "__main__":
    main()
