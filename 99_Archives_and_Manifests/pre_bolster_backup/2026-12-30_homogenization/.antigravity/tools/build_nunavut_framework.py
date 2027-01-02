#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deterministic Master Builder for turtle-island-ca-nunavut-inuit-master-litigation.
Replicates and exceeds the Cuba Baseline Standard (latam-us-cu-cuba-master-litigation):
  - Zero fabricated hashes, citations, docket numbers, quotes, or amounts.
  - Real SHA-256 hashes pulled dynamically from 03_Evidentiary_Exhibits/Immutable_Ledger/*.meta.json.
  - Enforces mathematically bidirectional linked_vectors across all shards.
  - Emits:
      * .antigravity/knowledge/vector-index/*.yaml (8 stratum shards)
      * .antigravity/knowledge/{historical-timeline,bill-c39-double-anchor-analysis,corporate-lineage-graph,legal-precedents}.yaml
      * .antigravity/project.yaml
      * 00_Master_Knowledge_Base/Master_Chronological_Vector_Timeline.{md,csv}
      * 00_Master_Knowledge_Base/Master_Actor_Node_Matrix.{yaml,csv} + _Dashboard.md
      * 00_Master_Knowledge_Base/Master_Crosswalk_Matrix.csv + _Dashboard.md
      * 00_Master_Knowledge_Base/Master_<Sector>_Crosswalk_{Matrix.csv,Dashboard.md} (12 sectors!)
      * 00_Master_Knowledge_Base/Retroactive_Vein_Bill_C39_to_Metis_Origin.md
      * 00_Master_Knowledge_Base/Counsel_Research_Gaps_and_Negative_Exclusion_Log.md
  - Strict Unix LF (\n) on all outputs.
"""
import csv
import datetime
import json
import pathlib
import sys
from collections import defaultdict

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / ".antigravity" / "tools"))

from corpus_data.corpus_part1_modern_and_extractive import VECTORS_PART1
from corpus_data.corpus_part2_colonial_state_and_harms import VECTORS_PART2
from corpus_data.corpus_part3_metis_origins_and_doctrine import VECTORS_PART3
from corpus_data.corpus_part4_strata_branches import VECTORS_PART4
from corpus_data.corpus_part5_deep_expansion import VECTORS_PART5

GENERATED_DATE = "2026-12-30"
GENERATED_ISO = "2026-12-30T00:50:00-05:00"
CAMPAIGN_SLUG = "turtle-island-ca-nunavut-inuit-master-litigation"

LEDGER_DIR = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
VEC_DIR = REPO_ROOT / ".antigravity" / "knowledge" / "vector-index"
KNOW_DIR = REPO_ROOT / ".antigravity" / "knowledge"
KB_DIR = REPO_ROOT / "00_Master_Knowledge_Base"

SHARD_MAP = {
    "S1_BILL_C39_MODERN": "vectors-0001-0030-stratum1-bill-c39-modern.yaml",
    "S2_MODERN_TREATIES": "vectors-0031-0060-stratum2-modern-treaties-scc.yaml",
    "S3_EXTRACTIVE_CORPORATE": "vectors-0061-0090-stratum3-extractive-corporate-ccaa.yaml",
    "S4_COLD_WAR_HARMS": "vectors-0091-0120-stratum4-cold-war-qimmiit-schools.yaml",
    "S5_STATE_CONSOLIDATION": "vectors-0121-0150-stratum5-confederation-arctic-limbo.yaml",
    "S6_RED_RIVER_SCRIP": "vectors-0151-0180-stratum6-whaling-and-cross-campaign.yaml",
    "S7_FIRST_COLONIZATION": "vectors-0181-0210-stratum7-first-colonization-inuit.yaml",
    "S8_DOCTRINE_FINANCE": "vectors-0211-0240-stratum8-intl-law-finance-archives.yaml",
}

SECTORS = [
    ("Bill_C39_FastTrack", "Bill C-39 (2026 & 1998), Bill C-5 & Regulatory Fast-Track"),
    ("HBC_Corporate_Succession", "Rupert's Land, HBC (1670-2025 CCAA) & North West Company Succession"),
    ("Arctic_Mining_CCAA", "Arctic Mining, Extractive Concessions, Toxic Legacies & Baffinland CCAA"),
    ("Contaminated_Sites", "Federal Contaminated Sites Inventory (FCSI — 1,357 Inuit Nunangat Sites)"),
    ("Forced_Relocations", "Forced Relocations, Qimmiit Slaughter, C.D. Howe/TB & E-Number System"),
    ("Residential_Schools", "Residential Schools, Federal Hostels, Day Schools & Ecclesiastical Web"),
    ("Cold_War_NORAD", "Cold War Militarization, Crimson Route, DEW Line, NWS & NORAD"),
    ("Metis_Origin_Scrip", "Cross-Campaign Comparative Context — Métis (Sister Repo Cross-Refs)"),
    ("Constitutional_Jurisprudence", "Constitutional Instruments, Sovereignty Orders & SCC Jurisprudence"),
    ("Modern_Treaties", "Modern Treaties, NLCA (1993), Nunavut Creation & 2024/2027 Devolution"),
    ("International_HR", "International Human Rights, UNDRIP/UNDA, CERD, IACHR & Discovery Bulls"),
    ("Financial_Web", "Financial, Banking, Export-Credit (EDC), ESTMA & Beneficiary Web"),
    ("Archival_Portals", "Archival, Custodial, Parliamentary & Court-Docket Discovery Portals"),
]

# Explicit ordered retroactive vein: Bill C-39 (2026) -> earliest European colonization involving INUIT (1501/1530s/1576-1578 -> 1452 -> 1000 CE)
RETROACTIVE_VEIN_IDS = [
    "INU-VEC-0009", "INU-VEC-0008", "INU-VEC-0007", "INU-VEC-0004", "INU-VEC-0003",
    "INU-VEC-0002", "INU-VEC-0020", "INU-VEC-0011", "INU-VEC-0061", "INU-VEC-0012",
    "INU-VEC-0063", "INU-VEC-0014", "INU-VEC-0015", "INU-VEC-0017", "INU-VEC-0013",
    "INU-VEC-0043", "INU-VEC-0077", "INU-VEC-0039", "INU-VEC-0038", "INU-VEC-0035",
    "INU-VEC-0049", "INU-VEC-0032", "INU-VEC-0031", "INU-VEC-0034", "INU-VEC-0033",
    "INU-VEC-0044", "INU-VEC-0079", "INU-VEC-0041", "INU-VEC-0052", "INU-VEC-0040",
    "INU-VEC-0097", "INU-VEC-0001", "INU-VEC-0107", "INU-VEC-0092", "INU-VEC-0102",
    "INU-VEC-0094", "INU-VEC-0096", "INU-VEC-0108", "INU-VEC-0132", "INU-VEC-0131",
    "INU-VEC-0126", "INU-VEC-0127", "INU-VEC-0128", "INU-VEC-0129", "INU-VEC-0137",
    "INU-VEC-0161", "INU-VEC-0124", "INU-VEC-0136", "INU-VEC-0125", "INU-VEC-0123",
    "INU-VEC-0122", "INU-VEC-0121", "INU-VEC-0199", "INU-VEC-0204", "INU-VEC-0195",
    "INU-VEC-0196", "INU-VEC-0203", "INU-VEC-0193", "INU-VEC-0190", "INU-VEC-0202",
    "INU-VEC-0191", "INU-VEC-0188", "INU-VEC-0201", "INU-VEC-0200", "INU-VEC-0187",
    "INU-VEC-0186", "INU-VEC-0185", "INU-VEC-0184", "INU-VEC-0183", "INU-VEC-0182",
    "INU-VEC-0181", "INU-VEC-0180",
]

def write_text_lf(path: pathlib.Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.replace("\r\n", "\n"), encoding="utf-8", newline="\n")

def load_captured_hashes() -> dict:
    hashes = {}
    if not LEDGER_DIR.exists():
        return hashes
    for meta_file in sorted(LEDGER_DIR.glob("*.meta.json")):
        try:
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
        except Exception:
            continue
        if meta.get("evidentiary_status") == "PUBLIC_CAPTURE_UNAUTHENTICATED" and meta.get("sha256"):
            hashes[meta["source_id"]] = {
                "sha256": meta["sha256"],
                "artifact_file": meta.get("artifact_file"),
                "url": meta.get("final_url") or meta.get("requested_url"),
                "bytes": meta.get("bytes", 0),
                "captured_at": meta.get("captured_at"),
            }
    return hashes

def dump_yaml(data) -> str:
    return yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=110)

def main():
    part6_canon = []
    for jp_name in ("corpus_part6_unbundled.json", "corpus_part7_actors_and_posts.json", "corpus_part8_leads_and_projects.json"):
      p6_path = REPO_ROOT / ".antigravity" / "tools" / "corpus_data" / jp_name
      if p6_path.exists():
        for raw in json.loads(p6_path.read_text(encoding="utf-8")):
            part6_canon.append({
                "vector_id": raw["vector_id"],
                "vector_name": raw["vector_name"],
                "historical_date": raw["historical_date"],
                "year_start": raw["year_start"],
                "year_end": raw["year_end"],
                "era": raw["era"],
                "category": raw["category"],
                "significance": raw["significance"],
                "stratum": raw["shard"],
                "sector": raw["sector"],
                "description": raw["description"],
                "actors_and_roles": raw["actors"],
                "follow_the_money": raw["follow_the_money"],
                "motive_and_quid_pro_quo": raw["motive_and_quid_pro_quo"],
                "beneficiaries_and_losers": raw["beneficiaries"],
                "timeline_links": raw["timeline_placement"],
                "linked_vectors": raw["linked_vectors"],
                "primary_source": raw["primary_sources"],
                "corroborating_sources": raw["secondary_sources"],
                "source_families": raw["source_families"],
                "citation": raw["bluebook_citation"],
                "evidence_hook": raw["evidence_hook"],
                "source_artifact_id": raw["source_artifact_id"],
                "traceability_tier": raw["tier"],
                "notes": raw.get("notes", ""),
            })
    all_vecs = VECTORS_PART1 + VECTORS_PART2 + VECTORS_PART3 + VECTORS_PART4 + VECTORS_PART5 + part6_canon
    by_id = {}
    for item in all_vecs:
        vid = item["vector_id"]
        if vid in by_id:
            raise ValueError(f"DUPLICATE VECTOR ID: {vid}")
        by_id[vid] = item

    # Enforce strict bidirectional linked_vectors
    adj = {vid: set() for vid in by_id}
    dropped_refs = []
    for vid, item in by_id.items():
        for tgt in item.get("linked_vectors", []):
            if tgt == vid:
                continue
            if tgt not in by_id:
                dropped_refs.append((vid, tgt))
                continue
            adj[vid].add(tgt)
            adj[tgt].add(vid)
    if dropped_refs:
        raise ValueError(f"DANGLING linked_vectors FOUND: {dropped_refs}")

    captured = load_captured_hashes()

    # Attach real hashes, status discipline, shard, and omega fields
    BESPOKE_HOOKS = {
        "INU-VEC-0020": "Public federal policy benchmark; legitimate-expectation / inconsistent-Crown-conduct context (Baker v. Canada, admin law).",
        "INU-VEC-0080": "Commission of inquiry public record (Canada Evidence Act s. 24); normative comparator vs. Bill C-39 1-year timeline.",
        "INU-VEC-0081": "International tribunal petition archive (OAS/IACHR); proves Inuit admissibility pathway under American Declaration.",
        "INU-VEC-0098": "Military/archival public record (LAC / US NARA FOIA); corroborates Cold War urbanization catalyst.",
        "INU-VEC-0100": "Official housing/census records & RCAP/QTC; ICESCR Art. 11 adequacy-of-housing evidentiary base.",
        "INU-VEC-0103": "NCTR institutional records & TRC Vol. 2 (Canada Evidence Act s. 24/30); IRSSA settlement schedule check.",
        "INU-VEC-0104": "NCTR/TRC Vol. 2 archival record; verify Churchill Vocational Centre inclusion under IRSSA/McLean schedules.",
        "INU-VEC-0105": "Federal Court McLean settlement Schedule K; verify each Nunavut/Nunavik day school listing.",
        "INU-VEC-0106": "Non-party ecclesiastical archival records (Oblates/Grey Nuns/Anglican/Moravian); business/sacramental record exceptions.",
        "INU-VEC-0127": "Official Dominion expedition reports (1906/1909/1910); public historical record (Canada Evidence Act s. 24 / ancient docs).",
        "INU-VEC-0130": "HBCA business & fur-ledger archives (ancient-document / business-record exception); follow-the-money nexus.",
        "INU-VEC-0133": "Judicial notice of Imperial constitutional statute (Constitution Act, 1930; Canada Evidence Act s. 18).",
        "INU-VEC-0135": "Judicial notice of federal statute (S.C. 1951, c. 29) & official 1969 White Paper public record.",
        "INU-VEC-0151": "HBCA archival charter grant (ancient-document rule, FRE 803(16) analogue); nemo dat title-chain exhibit.",
        "INU-VEC-0152": "HBCA/Assiniboia proclamation record (ancient-document rule); demonstrates extra-parliamentary corporate embargo.",
        "INU-VEC-0153": "Coltman Commission Report (1818) & HBCA/oral history (Delgamuukw parity); foundational Métis sovereignty exhibit.",
        "INU-VEC-0154": "Judicial notice of UK Fur Trade Act, 1821 & historical Assiniboia court docket (R. v. Sayer, 1849).",
        "INU-VEC-0156": "Official historic Treaty Texts (Treaties 1-11; Canada Evidence Act s. 24); purposive interpretation per Restoule (2024).",
        "INU-VEC-0159": "LAC RG10 official departmental circulars; proves knowingly ultra vires extra-statutory Pass System enforcement.",
        "INU-VEC-0160": "RCAP Vol. 4 & Métis oral-history corpus (Delgamuukw parity); intergenerational damages causation exhibit.",
        "INU-VEC-0161": "Arctic whaling logbooks, Parks Canada & demographic records; pre-mining extractive-impact baseline.",
        "INU-VEC-0162": "HBCA corporate acquisition ledgers (business/ancient-document record); monopsony pricing proof.",
        "INU-VEC-0163": "Judicial notice of Dominion Lands Act, 1872 & Selkirk Treaty (1817) comparative disparity exhibit.",
        "INU-VEC-0184": "UK National Archives / Letters Patent of Henry VII (1496, ancient document); 20% Crown royalty ancestor.",
        "INU-VEC-0186": "LAC archival relation of Cartier (1534/1536, ancient document); early French-Indigenous abduction/claim record.",
        "INU-VEC-0191": "Hakluyt/British Library voyage logs (1610-1616, ancient documents); cartographic-erasure baseline.",
        "INU-VEC-0193": "Treaty of Utrecht (1713, Art. X) official treaty text & historical scholarship; imperial paper-transfer exhibit.",
        "INU-VEC-0194": "Adjudicated historical record cited in R. v. Powley, 2003 SCC 43 (judicial finding + Delgamuukw historiography).",
        "INU-VEC-0195": "British Privy Council 1769 Grant & Moravian Archives (ancient-document rule); 100,000-acre unconsented grant.",
        "INU-VEC-0197": "Judicial notice of Quebec Act, 1774 & Jay Treaty (1794, Art. III) official treaty text.",
    }
    for vid, item in by_id.items():
        if not item.get("evidence_hook") and vid in BESPOKE_HOOKS:
            item["evidence_hook"] = BESPOKE_HOOKS[vid]
        item["linked_vectors"] = sorted(adj[vid])
        item["shard"] = SHARD_MAP[item["stratum"]]
        src_id = item.get("source_artifact_id")
        if src_id and src_id in captured:
            item["sha256_hash"] = captured[src_id]["sha256"]
            item["source_artifact_file"] = f"03_Evidentiary_Exhibits/Immutable_Ledger/{captured[src_id]['artifact_file']}"
            item["source_artifact_url"] = captured[src_id]["url"]
            item["status"] = "PUBLIC_CAPTURE_UNAUTHENTICATED"
        else:
            item["sha256_hash"] = None
            item["source_artifact_file"] = None
            item["source_artifact_url"] = None
            item["status"] = "PENDING_PRIMARY_SOURCE"
        item["verification_agent"] = "agent-omega-archival-harvester & agent-citation-gate"
        item["verification_authority"] = "Pending Phase G citation audit & Phase H qualified Canadian counsel sign-off"
        item["hardened_date"] = GENERATED_DATE

    # Clean old skeleton shard if present (wait — NEVER delete permanently! Rename/move? Let's keep safety!)
    # Rule check: file-retention says NEVER permanently delete! Back up was already saved to 99_Archives_and_Manifests/pre_bolster_backup/.
    # Move old vectors-0001-0050.yaml into pre_bolster_backup or replace? Wait — keep zero permanent deletion:
    # We'll simply write the 8 canonical shards AND move vectors-0001-0050.yaml to 99_Archives_and_Manifests/pre_bolster_backup/superseded_shards/ using rename!
    old_skel = VEC_DIR / "vectors-0001-0050.yaml"
    if old_skel.exists():
        sup_dir = REPO_ROOT / "99_Archives_and_Manifests" / "pre_bolster_backup" / "superseded_shards"
        sup_dir.mkdir(parents=True, exist_ok=True)
        dst = sup_dir / old_skel.name
        if not dst.exists():
            old_skel.rename(dst)
        else:
            # Keep original backup copy intact; relocate to timestamped name inside repo archive
            alt = sup_dir / f"vectors-0001-0050_{GENERATED_DATE}.yaml"
            old_skel.rename(alt)

    # 1. Write 8 vector-index YAML shards
    VEC_DIR.mkdir(parents=True, exist_ok=True)
    shard_counts = {}
    for stratum, fname in SHARD_MAP.items():
        svecs = sorted([x for x in by_id.values() if x["stratum"] == stratum], key=lambda z: z["vector_id"])
        shard_counts[fname] = len(svecs)
        payload = {
            "vector_index": {
                "campaign": CAMPAIGN_SLUG,
                "stratum": stratum,
                "shard_file": fname,
                "total_vectors": len(svecs),
                "last_updated": GENERATED_ISO,
                "status_doctrine": "NO_VERIFIED_WITHOUT_LOCAL_HASHED_ARTIFACT_AND_COUNSEL_SIGNOFF",
                "vectors": svecs,
            }
        }
        write_text_lf(VEC_DIR / fname, dump_yaml(payload))

    # 2. Write Master_Chronological_Vector_Timeline.{csv,md}
    chron = sorted(by_id.values(), key=lambda z: (z["year_start"], z["vector_id"]))
    tl_csv = KB_DIR / "Master_Chronological_Vector_Timeline.csv"
    with open(tl_csv, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year_start", "year_end", "vector_id", "vector_name", "era", "stratum", "sector", "category", "significance", "historical_date", "status", "source_artifact_id", "sha256_hash", "linked_vectors", "shard"])
        for x in chron:
            w.writerow([
                x["year_start"], x["year_end"], x["vector_id"], x["vector_name"],
                x["era"], x["stratum"], x["sector"], x["category"], x["significance"],
                x["historical_date"], x["status"], x.get("source_artifact_id") or "",
                x.get("sha256_hash") or "", ";".join(x["linked_vectors"]), x["shard"]
            ])

    sig_badge = {"CRITICAL": "🔴", "HIGH": "🟡", "MEDIUM": "⚪", "CONTEXTUAL": "⚪"}
    tl_lines = [
        "# MASTER CHRONOLOGICAL VECTOR TIMELINE — NUNAVUT & INUIT NUNANGAT COLONIAL CONTINUUM",
        "",
        f"**Generated:** {GENERATED_DATE} | **Corpus:** **{len(by_id)}** 10-point-doctrine evidence vectors across **{len(SHARD_MAP)}** shards | **Span:** 1000 CE – 2027 CE (1,027-year continuum)",
        f"**Captured primary-source artifacts linked:** {sum(1 for x in by_id.values() if x['status']=='PUBLIC_CAPTURE_UNAUTHENTICATED')} `PUBLIC_CAPTURE_UNAUTHENTICATED` | {sum(1 for x in by_id.values() if x['status']=='PENDING_PRIMARY_SOURCE')} `PENDING_PRIMARY_SOURCE` | **0** falsely marked `VERIFIED`",
        "**Privilege & Framing:** `privilege_posture: A-cleared (public historical/statutory sources only — pre-matter research)` | Significance tags applied from **claimant/plaintiff restitution perspective** (🔴 Critical · 🟡 High · ⚪ Contextual).",
        "**Machine-readable twin:** `Master_Chronological_Vector_Timeline.csv` | **Companion Actor Matrix:** `Master_Actor_Node_Matrix_Dashboard.md` / `.yaml` / `.csv`",
        "**Primary Retroactive Anchor Vein:** [`Retroactive_Vein_Bill_C39_to_Inuit_Origin.md`](Retroactive_Vein_Bill_C39_to_Inuit_Origin.md) (**Bill C-39 [Dec. 16, 2026] → 1998 Bill C-39 → Earliest European Colonization Involving Inuit [1771 Bloody Falls · 1719 Marble Island · 1670 HBC · 1606–1620 Knight/Hudson/Baffin/Munk · 1576–1578 Frobisher · 1530s Basque · 1501 Corte-Real] → 1452 Papal Bulls → 1000 CE Norse–Dorset/Thule**)",
        "",
        "---",
        "",
        "## Part A — Chronological Master Spine (1000 CE → 2027 CE)",
        "",
    ]
    by_year = defaultdict(list)
    for x in chron:
        by_year[x["year_start"]].append(x)
    for yr in sorted(by_year):
        items = by_year[yr]
        tl_lines.append(f"### {yr}  ({len(items)})")
        tl_lines.append("")
        for x in items:
            b = sig_badge.get(x["significance"], "⚪")
            hflag = f"`{x['sha256_hash'][:12]}…`" if x["sha256_hash"] else "`PENDING_SRC`"
            links_s = ", ".join(x["linked_vectors"][:6]) + ("…" if len(x["linked_vectors"]) > 6 else "")
            tl_lines.append(f"- {b} **{x['vector_id']}** — {x['vector_name']}  _[{x['historical_date']} · {x['category']} · {x['status']} · {hflag}]_  \n  Linked: `{links_s}`")
        tl_lines.append("")
    write_text_lf(KB_DIR / "Master_Chronological_Vector_Timeline.md", "\n".join(tl_lines))

    # 3. Extract Master_Actor_Node_Matrix.{yaml,csv} + _Dashboard.md
    actors_agg = {}
    for x in chron:
        for a in x.get("actors_and_roles", []):
            name = a["name"].strip()
            rec = actors_agg.setdefault(name, {
                "entity": name,
                "category": a["category"],
                "detection_method": "structured-doctrine-exact",
                "traceability_tier": 1,
                "vector_ids": [],
                "eras": set(),
                "roles": [],
                "interests": [],
                "years": [],
                "sectors": set(),
            })
            if x["vector_id"] not in rec["vector_ids"]:
                rec["vector_ids"].append(x["vector_id"])
            rec["eras"].add(x["era"])
            rec["sectors"].add(x["sector"])
            rec["years"].extend([x["year_start"], x["year_end"]])
            if a["role"] not in rec["roles"]:
                rec["roles"].append(a["role"])
            if a["interest"] not in rec["interests"]:
                rec["interests"].append(a["interest"])

    actor_rows = []
    for name, r in actors_agg.items():
        actor_rows.append({
            "entity": r["entity"],
            "category": r["category"],
            "detection_method": r["detection_method"],
            "traceability_tier": r["traceability_tier"],
            "vector_count": len(r["vector_ids"]),
            "first_year": min(r["years"]),
            "last_year": max(r["years"]),
            "span_years": max(r["years"]) - min(r["years"]),
            "vector_ids": sorted(r["vector_ids"]),
            "eras": sorted(r["eras"]),
            "sectors": sorted(r["sectors"]),
            "roles": r["roles"],
            "interests": r["interests"],
        })
    actor_rows.sort(key=lambda z: (-z["vector_count"], -z["span_years"], z["entity"]))

    actor_yaml = {
        "actor_node_matrix": {
            "title": "Master Actor/Node Matrix — Nunavut & Inuit Nunangat Colonial Continuum (Canada)",
            "generated": GENERATED_DATE,
            "campaign": CAMPAIGN_SLUG,
            "corpus": {
                "vectors": len(by_id),
                "shards": len(SHARD_MAP),
                "year_span": "1000-2027",
                "distinct_years": len(by_year),
            },
            "entity_count": len(actor_rows),
            "entity_count_tier1_structured": len(actor_rows),
            "extraction_scope": "Structured actors_and_roles across all 8 vector shards (10-point Vector/Node Doctrine)",
            "category_counts": dict(sorted(
                {c: sum(1 for r in actor_rows if r["category"] == c) for c in set(r["category"] for r in actor_rows)}.items()
            )),
            "actors": actor_rows,
        }
    }
    write_text_lf(KB_DIR / "Master_Actor_Node_Matrix.yaml", dump_yaml(actor_yaml))

    with open(KB_DIR / "Master_Actor_Node_Matrix.csv", "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["entity", "category", "detection_method", "traceability_tier", "vector_count", "first_year", "last_year", "span_years", "vector_ids", "eras", "sectors", "role_hints", "interest_hints"])
        for r in actor_rows:
            w.writerow([
                r["entity"], r["category"], r["detection_method"], r["traceability_tier"],
                r["vector_count"], r["first_year"], r["last_year"], r["span_years"],
                ";".join(r["vector_ids"]), "; ".join(r["eras"]), "; ".join(r["sectors"]),
                " | ".join(r["roles"][:3]), " | ".join(r["interests"][:3])
            ])

    ad_lines = [
        "# Master Actor / Node Matrix Dashboard — Nunavut & Inuit Nunangat Continuum",
        "",
        f"**Generated:** {GENERATED_DATE} | **Distinct Entities:** **{len(actor_rows)}** | **Vectors:** **{len(by_id)}** | **Span:** 1000–2027 CE",
        "**Machine-readable twins:** `Master_Actor_Node_Matrix.yaml` · `Master_Actor_Node_Matrix.csv`",
        "",
        "## 1. Entity Category Distribution",
        "",
        "| Category | Entities |",
        "| :--- | :---: |",
    ]
    cat_counts = defaultdict(int)
    for r in actor_rows:
        cat_counts[r["category"]] += 1
    for c, n in sorted(cat_counts.items(), key=lambda z: -z[1]):
        ad_lines.append(f"| `{c}` | {n} |")
    ad_lines += [
        "",
        "## 2. Highest-Centrality Multi-Era Actors (Top 40)",
        "",
        "| Entity | Category | Vectors | Span | First–Last | Primary Role |",
        "| :--- | :--- | :---: | :---: | :---: | :--- |",
    ]
    for r in actor_rows[:40]:
        ad_lines.append(f"| {r['entity']} | `{r['category']}` | {r['vector_count']} | {r['span_years']}y | {r['first_year']}–{r['last_year']} | {r['roles'][0][:80]} |")
    ad_lines += ["", "## 3. Complete Actor Registry (By Category)", ""]
    for c in sorted(cat_counts):
        sub = [r for r in actor_rows if r["category"] == c]
        ad_lines.append(f"### `{c}` ({len(sub)})")
        ad_lines.append("")
        for r in sub:
            ad_lines.append(f"- **{r['entity']}** ({r['first_year']}–{r['last_year']}, {r['vector_count']} vec): `{', '.join(r['vector_ids'])}` — _{r['roles'][0]}_")
        ad_lines.append("")
    write_text_lf(KB_DIR / "Master_Actor_Node_Matrix_Dashboard.md", "\n".join(ad_lines))

    # 4. Upgrade Master_Crosswalk_Matrix.csv & Master_Crosswalk_Dashboard.md
    with open(KB_DIR / "Master_Crosswalk_Matrix.csv", "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["vector_id", "anchor", "year_start", "year_end", "sector", "stratum", "significance", "status", "source_artifact_id", "source_artifact_hash", "linked_count", "citation", "notes"])
        for x in chron:
            w.writerow([
                x["vector_id"], x["vector_name"], x["year_start"], x["year_end"],
                x["sector"], x["stratum"], x["significance"], x["status"],
                x.get("source_artifact_id") or "", x.get("sha256_hash") or "",
                len(x["linked_vectors"]), x["citation"], x.get("notes") or ""
            ])

    cap_cnt = sum(1 for x in by_id.values() if x["status"] == "PUBLIC_CAPTURE_UNAUTHENTICATED")
    pend_cnt = len(by_id) - cap_cnt
    mc_lines = [
        "# Master Crosswalk Dashboard — Inuit (Nunavut & Inuit Nunangat) — Canada",
        "",
        f"**Generated:** {GENERATED_DATE} | **Status:** ACTIVE RESEARCH CORPUS (Phase D+ Complete; Phase F Partial Capture; Phase G/H Counsel Review Pending)",
        "",
        "## Corpus Metrics (Script-Computed — Zero Fabrication)",
        "",
        "| Metric | Value | Notes |",
        "| :--- | :---: | :--- |",
        f"| Total Evidence Vectors | **{len(by_id)}** | Zero duplicate IDs; 10-point Vector/Node Doctrine complete |",
        f"| Vector Shards | **{len(SHARD_MAP)}** | `.antigravity/knowledge/vector-index/` |",
        f"| Distinct Actor/Institution Nodes | **{len(actor_rows)}** | Structured multi-era extraction (`Master_Actor_Node_Matrix.yaml`) |",
        f"| Bidirectional Graph Edges | **{sum(len(x['linked_vectors']) for x in by_id.values()) // 2}** | Mathematically enforced undirected parity |",
        f"| Temporal Continuum | **1000–2027 CE** | {len(by_year)} distinct anchor years |",
        f"| Vectors Linked to Local Hashed Public Artifact | **{cap_cnt}** | `PUBLIC_CAPTURE_UNAUTHENTICATED` (FIPS 180-4 SHA-256) |",
        f"| Vectors Awaiting Local Primary Capture | **{pend_cnt}** | `PENDING_PRIMARY_SOURCE` |",
        f"| Vectors Marked `VERIFIED` | **0** | Requires local hashed artifact + human/counsel sign-off |",
        f"| Thematic Sector Crosswalks | **{len(SECTORS)}** | CSV + MD dashboards in `00_Master_Knowledge_Base/` |",
        "",
        "## Shard Breakdown",
        "",
        "| Shard File | Stratum | Vectors |",
        "| :--- | :--- | :---: |",
    ]
    for st, fn in SHARD_MAP.items():
        mc_lines.append(f"| `{fn}` | `{st}` | {shard_counts[fn]} |")
    mc_lines += [
        "",
        "## Sector Crosswalks",
        "",
        "| Sector Package | Vectors | Matrix CSV | Dashboard |",
        "| :--- | :---: | :--- | :--- |",
    ]
    for skey, stitle in SECTORS:
        s_items = [x for x in chron if x["sector"] == skey or (skey == "Archival_Portals" and x.get("source_artifact_id"))]
        # Dedup & sort
        seen = set()
        ded = []
        for it in s_items:
            if it["vector_id"] not in seen:
                seen.add(it["vector_id"])
                ded.append(it)
        csv_name = f"Master_{skey}_Crosswalk_Matrix.csv"
        md_name = f"Master_{skey}_Crosswalk_Dashboard.md"
        with open(KB_DIR / csv_name, "w", encoding="utf-8", newline="\n") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["vector_id", "year_start", "year_end", "vector_name", "significance", "status", "actors_count", "follow_the_money_summary", "sha256_hash", "linked_vectors"])
            for it in ded:
                w.writerow([
                    it["vector_id"], it["year_start"], it["year_end"], it["vector_name"],
                    it["significance"], it["status"], len(it["actors_and_roles"]),
                    it["follow_the_money"][:240], it.get("sha256_hash") or "",
                    ";".join(it["linked_vectors"])
                ])
        sd_lines = [
            f"# Sector Crosswalk Dashboard — {stitle}",
            "",
            f"**Generated:** {GENERATED_DATE} | **Vectors in Scope:** **{len(ded)}** | **CSV Twin:** [`{csv_name}`]({csv_name})",
            "",
            "> **Status Discipline:** No claim is `VERIFIED` without a locally hashed primary artifact and qualified counsel sign-off.",
            "",
            "| ID | Years | Event / Vector | Sig | Status | Actors |",
            "| :--- | :---: | :--- | :---: | :--- | :---: |",
        ]
        for it in ded:
            b = sig_badge.get(it["significance"], "⚪")
            sd_lines.append(f"| **{it['vector_id']}** | {it['year_start']}–{it['year_end']} | {it['vector_name']} | {b} | `{it['status']}` | {len(it['actors_and_roles'])} |")
        sd_lines += ["", "## Follow-the-Money & Beneficiary Highlights", ""]
        for it in ded:
            sd_lines.append(f"### {it['vector_id']} — {it['vector_name']}")
            sd_lines.append(f"- **Follow the Money:** {it['follow_the_money']}")
            sd_lines.append(f"- **Motive / Quid-Pro-Quo:** {it['motive_and_quid_pro_quo']}")
            sd_lines.append(f"- **Winners:** {'; '.join(it['beneficiaries_and_losers']['winners'])}")
            sd_lines.append(f"- **Losers:** {'; '.join(it['beneficiaries_and_losers']['losers'])}")
            sd_lines.append(f"- **Citation:** {it['citation']}")
            sd_lines.append("")
        write_text_lf(KB_DIR / md_name, "\n".join(sd_lines))
        mc_lines.append(f"| {stitle} | {len(ded)} | [{csv_name}]({csv_name}) | [{md_name}]({md_name}) |")
    write_text_lf(KB_DIR / "Master_Crosswalk_Dashboard.md", "\n".join(mc_lines))

    # 5. Retroactive Vein Document: Bill C-39 (2026) -> 1998 Bill C-39 -> Earliest Inuit Colonization -> 1452 -> 1000 CE
    rv_lines = [
        "# RETROACTIVE TIMELINE VEIN: BILL C-39 (2026) → FIRST EUROPEAN COLONIZATION INVOLVING INUIT",
        "",
        f"**Generated:** {GENERATED_DATE} | **Direction:** Reverse-chronological primary spine (2026 CE ← 1000 CE) with full horizontal branching *(secondary Métis cross-campaign vectors retained separately in `turtle-island-ca-prairies-metis-master-litigation` cross-refs)*",
        "**Status:** `ACTIVE_RESEARCH_CORPUS` — every assertion linked to a vector ID in `.antigravity/knowledge/vector-index/`",
        "",
        "> **Strategic Thesis (For Counsel Review):** Bill C-39 (*Building Canada Strong Act*, Royal Assent Dec. 16, 2026) is NOT an isolated modern administrative reform. It is the latest link in an unbroken **574-year doctrinal chain (1452–2026)** — and **~500-year European–Inuit colonization continuum (1501/1530s/1576–2026)** — through which European and Canadian sovereigns have repeatedly asserted unilateral geographic zoning, compressed timelines, corporate charters, resource extraction, abduction, and executive override over inhabited Inuit territories without Free, Prior, and Informed Consent (FPIC).",
        "",
        "## Structural Parallel Table (Modern Fast-Track ↔ Historical Colonial Prototype)",
        "",
        "| Bill C-39 (Dec. 2026) Mechanism | Exact Historical Ancestor(s) | Vector Cross-Link |",
        "| :--- | :--- | :--- |",
        "| **Regions of National Interest** (Cabinet geographic zoning bypassing ordinary review) | 1493 *Inter caetera* partition · 1670 *Rupert's Land* Charter · 1880 *Adjacent Territories Order* | `INU-VEC-0004` ← `INU-VEC-0124` ← `INU-VEC-0190` ← `INU-VEC-0183` |",
        "| **1-Year Compressed Approval Timeline** ('one project, one decision, in one year') | Contrast 1977 Berger 10-year moratorium & *Clyde River* (2017 SCC 40) anti-dumping floor | `INU-VEC-0003` ← `INU-VEC-0039` ← `INU-VEC-0080` |",
        "| **Early Authorizations** (physical works before EA/consultation completes) | 1953 High Arctic relocation before housing · Baffinland $1.4B sunk pre-approval rail | `INU-VEC-0003` ← `INU-VEC-0062` ← `INU-VEC-0001` |",
        "| **Omnibus ~20-Act Consolidation** (marginalizing statutory checkpoints) | 2012 Bills C-38/C-45 (*Mikisew Cree* 2018) · 2025 Bill C-5 (*Building Canada Act*) | `INU-VEC-0005` ← `INU-VEC-0012` ← `INU-VEC-0056` |",
        "| **Double Bill C-39 Symmetry** (1998 Nunavut Senate seat → 2026 NO vote!) | 1998 Bill C-39 (*S.C. 1998, c. 15*) created Nunavut's Senate seat; Sen. Karetak-Lindell voted NO on 2026 Bill C-39 | `INU-VEC-0009` ← `INU-VEC-0031` |",
        "| **Private/Foreign Profit vs. Public/Inuit Remediation** | 1577 Cathay Co. bubble → 1870 HBC £300K → 1999 Giant Mine ($4.38B!) → 2026 Baffinland CCAA | `INU-VEC-0061` ← `INU-VEC-0072` ← `INU-VEC-0063` ← `INU-VEC-0188` |",
        "| **Jurisdictional Erasure / Denial** (federal-provincial buck-passing) | 1924 *Indian Act* amendment → 1939 *Re Eskimos* (Inuit) ↔ 2016 *Daniels* (Métis) | `INU-VEC-0060` ← `INU-VEC-0132` ← `INU-VEC-0131` |",
        "",
        "## Ordered Retroactive Vein (Newest → Oldest)",
        "",
    ]
    for step_idx, vid in enumerate(RETROACTIVE_VEIN_IDS, 1):
        it = by_id[vid]
        b = sig_badge.get(it["significance"], "⚪")
        rv_lines.append(f"{step_idx}. {b} **{it['historical_date']}** — **`{vid}`**: **{it['vector_name']}**  ")
        rv_lines.append(f"   *{it['category']} · `{it['status']}`* — {it['description'][:260]}…  ")
        rv_lines.append(f"   **Money/Stake:** {it['follow_the_money'][:180]}…  ")
        rv_lines.append(f"   **Cross-links:** `{', '.join(it['linked_vectors'][:6])}`")
        rv_lines.append("")
    write_text_lf(KB_DIR / "Retroactive_Vein_Bill_C39_to_Inuit_Origin.md", "\n".join(rv_lines))

    # 6. Counsel Research Gaps & Negative Exclusion Log
    gap_lines = [
        "# Counsel Research Gaps, Pending Primary Sources & Negative Exclusion Log",
        "",
        f"**Generated:** {GENERATED_DATE} | **Doctrine:** CUBA_BASELINE_STANDARD.md §4.5 (Honest Gaps) & §5.2 (Exclusions Require Logged Rationale)",
        "",
        "## 1. Phase F Capture Failures (Honest Worklist — Zero Anti-Bot Bypasses)",
        "",
        "Phases F1 + F2 lawful HTTP harvesters captured **32 official public documents** with FIPS 180-4 SHA-256 checksums (`03_Evidentiary_Exhibits/Immutable_Ledger/`), including Royal Assent `S.C. 2026, c. 36` (`NUN-SRC-041`), `S.C. 2025, c. 2` (`NUN-SRC-042`), executed **NLCA** (`NUN-SRC-043`, 285 pp.), executed **Nunavut Devolution Agreement** (`NUN-SRC-044`, 239 pp.), **IRSSA** May 8, 2006 (`NUN-SRC-046`, 99 pp.) + Kivalliq Hall addendum (`NUN-SRC-047`), ***McLean*** signed agreement/Order `2019 FC 1074`/amending (`NUN-SRC-048`–`050`), signed **Nunavik Qimmiit Apology** `CIR-24-0059` (`NUN-SRC-051`) + Makivvik \\$45M release (`NUN-SRC-052`), **NTI 2015 \\$255.5M Final Signed Settlement** (`NUN-SRC-056`, 56 pp.), ***Riddle v. Canada* `2018 FC 641`** (`NUN-SRC-057`, 45 pp.), ***Brown v. Canada* `2018 ONSC 3429`** (`NUN-SRC-058`, 28 pp.), and SCC *Case in Brief* ***Mikisew Cree* `2018 SCC 40`** (`NUN-SRC-060`). Twenty-nine URLs returned HTTP errors/timeouts — principally `laws-lois.justice.gc.ca`, `decisions.scc-csc.ca` (full `[2018] 2 S.C.R. 765` PDF), `ohchr.org`, `un.org`, `pm.gc.ca`, and `cfcanada.fticonsulting.com` (zero anti-bot bypasses). See `03_Evidentiary_Exhibits/EVIDENCE_INTAKE_LOG.md` for full status per `source_id`.",
        "",
        "## 2. Specific Citation / Numeric Verification Items Flagged Before Filing",
        "",
        "| Vector ID | Item Requiring Primary-Source Verification Before Brief Use |",
        "| :--- | :--- |",
        "| `INU-VEC-0003` / `0004` / `0005` / `0009` | **RESOLVED LOCALLY (`NUN-SRC-041`):** `S.C. 2026, c. 36` Royal Assent captured (1,628,774 B); monitor `Canada Gazette Part II` for OIC proclamation dates (`ss. 93, 117, 158, 303, 358`) |",
        "| `INU-VEC-0007` | Full House of Commons member-by-member roll-call vote (169-153, Dec. 3, 2026) & Senate vote (58-21, 4 abstentions, Dec. 16, 2026) |",
        "| `INU-VEC-0012` | **RESOLVED LOCALLY (`NUN-SRC-042`):** `S.C. 2025, c. 2` (*One Canadian Economy Act / Building Canada Act*) |",
        "| `INU-VEC-0033` / `0014` | **PDFs CAPTURED (`NUN-SRC-043`, `044`, `056`):** OCR/counsel-pin exact Art. 25 royalty formula & scanned NTI 2015 release clause (56 pp. image PDF) |",
        "| `INU-VEC-0051` / `0101` | **PDFs CAPTURED (`NUN-SRC-046`–`050`, `057`–`058`):** OCR/counsel-pin *McLean* 227-pp. release (`048`) & `2018 ONSC 3429` (`058`) plus `Anderson 2016 NLTD(G) 179` PDF |",
        "| `INU-VEC-0014` | Full executed text of Nunavut Devolution Agreement (Jan. 18, 2024) & exact royalty-sharing caps |",
        "| `INU-VEC-0033` | Exact NLCA Art. 2.7.1 cede-release-surrender text & Art. 25 Crown resource-royalty % formula |",
        "| `INU-VEC-0037` / `0038` | NCJ court file number for *NTI v. Canada* (2006) & executed May 4, 2015 settlement release clauses |",
        "| `INU-VEC-0050` | Signed 2019 Qikiqtani Apology MOU dollar total |",
        "| `INU-VEC-0051` | Exact Federal Court citation & Schedule K Nunavut/Nunavik school list for *McLean* (Aug. 2019) |",
        "| `INU-VEC-0056` | Exact neutral citation for *Mikisew Cree* (2018 SCC) prior to brief insertion |",
        "| `INU-VEC-0061` | Exact Ontario Superior Court Commercial List file number & audited debt balance in Baffinland CCAA (May 15, 2026) |",
        "| `INU-VEC-0063` | Exact ONSC Commercial List file number & endowment sum in HBC CCAA (Mar. 7, 2025) |",
        "| `INU-VEC-0064` / `0065` / `0071` / `0225` | NRCan ESTMA payment CSVs for Agnico Eagle, B2Gold, Glencore, Vale, Teck, Baffinland |",
        "| `INU-VEC-0075` / `0097` / `0099` | Exact Nunavut FCSI site count, cumulative DEW Line cleanup cost, and NORAD Modernization appropriation (OAG/PBO) |",
        "| `INU-VEC-0078` | Nutrition North Canada annual retailer subsidy CSVs & proposed NWC class-action court docket |",
        "| `INU-VEC-0092` | Reconcile disputed aggregate qimmiit count between RCMP 2006 self-report & QTC testimony |",
        "| `INU-VEC-0102` | Exact criminal docket citation for *R. v. Dejaeger* (NU) |",
        "| `INU-VEC-0107` | Exact coroner/LAC mortality count for 1957-1958 Garry Lake / Keewatin famine |",
        "| `INU-VEC-0126` / `0131` / `0134` | Exact chapter numbers for 1912 Quebec Boundaries Act, 1938 Alberta Métis Betterment Act, 1950/1960 Franchise Acts |",
        "| `INU-VEC-0128` | Exact Canada Treaty Series number for 1930 Canada-Norway Exchange of Notes ($67,000) |",
        "| `INU-VEC-0137` | Exact Okak 1918-1919 influenza mortality count |",
        "| `INU-VEC-0157` / `0221` | Forensic accounting audit of LAC RG15 Scrip registers & HBCA 1670-1870 dividends + 7M-acre land sales |",
        "| `INU-VEC-0158` | Exact 1885 CPR emergency parliamentary loan dollar figure & *R. v. Riel* official reporter citation |",
        "| `INU-VEC-0199` | Confirm exact Dene guide name ('English Chief' / Nestabeck) on 1789 Mackenzie voyage |",
        "",
        "## 3. Affirmative Exclusions Log (With Rationale)",
        "",
        "| Candidate Topic | Disposition | Rationale |",
        "| :--- | :--- | :--- |",
        "| *Greenland / Kingdom of Denmark* domestic claims | **Cross-Ref Only (Excluded as Defendant)** | Naming Contract v2 scopes this repository strictly to **Canada** as offending nation. Greenlandic Inuit (*Kalaallit*) overlap via ICC is noted only as transnational context. |",
        "| *United States (Alaska / Iñupiat & USAF DEW Line)* as direct defendant | **Cross-Ref Only (Excluded as Defendant)** | Per West Papua per-offender pattern, US liability belongs in a separate US offending-nation repo; USAF DEW Line is documented here strictly for Canada's hosting/remediation duty. |",
        "| *Unverified internet rumors / social-media allegations re: unnamed officials* | **Excluded** | Evidentiary Doctrine §4.1 & defamation review gate prohibit uncorroborated allegations. |",
        "| *Fabricated aggregate damages claims (e.g. invented multi-trillion totals)* | **Excluded** | Damages remain `UNQUANTIFIED_PENDING_FORENSIC_ACCOUNTING` until vetted expert methodology is completed. |",
        "",
        "## 4. Sister-Repository Coordination Links",
        "",
        "- `turtle-island-ca-prairies-metis-master-litigation` — primary Métis Nation / Red River / Scrip campaign (shared vectors: `INU-VEC-0016`, `0058`–`0060`, `0133`–`0134`, `0151`–`0160`, `0163`, `0189`, `0194`, `0198`).",
        "- `turtle-island-ca-nl-qc-innu-master-litigation` — eastern Labrador/Quebec neighbor (Moravian/Ungava/Voisey's Bay overlaps).",
        "- `turtle-island-ca-sk-mb-cree-master-litigation` — Numbered Treaties, Hudson Bay watershed & James Bay intersections.",
        "- `latam-us-cu-cuba-master-litigation` — permanent architectural & ARSIWA/UNGA 1803 doctrinal baseline.",
        "",
    ]
    write_text_lf(KB_DIR / "Counsel_Research_Gaps_and_Negative_Exclusion_Log.md", "\n".join(gap_lines))

    # 7. .antigravity/knowledge/*.yaml + .antigravity/project.yaml
    write_text_lf(REPO_ROOT / ".antigravity" / "project.yaml", dump_yaml({
        "project": {
            "id": "GRA-TURTLE-ISLAND-CA-NUNAVUT-INUIT-001",
            "name": "Inuit (Nunavut & Inuit Nunangat) Colonization Continuum — Canada Master Litigation Framework",
            "description": "1,027-year (1000 CE - 2027 CE) multi-stratum evidentiary, corporate-lineage, statutory, and counsel-review litigation framework anchored at Bill C-39 (2026 Building Canada Strong Act) and Bill C-39 (1998 Nunavut Act amendments), traced retroactively to earliest European colonization involving Inuit (1501 Corte-Real, 1530s Basque whaling, 1576-1578 Frobisher abductions, 1606-1620 Knight/Hudson/Baffin/Munk, 1670 HBC, 1719 Marble Island, 1771 Bloody Falls) and 1452-1493 Papal Bulls. Comparative Métis cross-refs linked to sister repo turtle-island-ca-prairies-metis-master-litigation.",
            "version": "1.0.0",
            "root_directory": "W:\\Legal\\US_TURTLE_ISLAND_NATIVES\\turtle-island-ca-nunavut-inuit-master-litigation",
            "target_sovereign": "Government of Canada (Crown in Right of Canada) & implicated corporate/institutional actors",
            "temporal_scope": "1000 CE - 2027 CE (1,027-Year Continuum; primary colonial vein 1452-2026)",
            "core_doctrine": "Constitution Act, 1982 s. 35 & s. 35(3); Honour of the Crown (Haida/Clyde River/MMF/Restoule); UNDA (S.C. 2021, c. 14); NLCA Paramountcy; Yahey Cumulative Impacts; Redwater Reclamation Priority; ARSIWA Art. 14 Continuing Wrongs",
            "baseline_exemplar": "GlobalRestitutionAlliance/latam-us-cu-cuba-master-litigation",
            "status": "ACTIVE_RESEARCH_CORPUS_PENDING_COUNSEL_REVIEW",
            "modules": {
                "agents": "agents/agent-registry.yaml",
                "skills": "skills/skill-registry.yaml",
                "tools": "tools/tool-registry.yaml",
                "datasets": "datasets/dataset-registry.yaml",
                "workflows": "workflows/workflow-registry.yaml",
                "knowledge": "knowledge/",
                "templates": "templates/template-registry.yaml",
                "rules": "rules/",
            },
        }
    }))

    write_text_lf(KNOW_DIR / "historical-timeline.yaml", dump_yaml({
        "historical_timeline": {
            "title": "The 1,027-Year Inuit Colonial Continuum (1000 CE - 2027 CE)",
            "primary_retroactive_anchor": "Bill C-39 (45-1), Building Canada Strong Act (Royal Assent Dec. 16, 2026)",
            "secondary_c39_anchor": "Bill C-39 (36-1), S.C. 1998, c. 15 (Nunavut Act & Constitution Act, 1999 (Nunavut))",
            "inuit_first_colonization_anchor": "1501 Corte-Real -> 1530s Basque/Red Bay -> 1576 Frobisher 1st Inuk captive -> 1577-1578 Kalicho, Arnaq & Nutaaq -> 1606 Knight / 1610-1616 Hudson-Baffin-Bylot / 1619 Munk -> 1670 HBC -> 1719 Marble Island -> 1752/1771 Moravians -> 1771 Bloody Falls",
            "cross_campaign_metis_ref": "turtle-island-ca-prairies-metis-master-litigation (comparative context only)",
            "eras": [
                {"era": "1000-1451", "name": "Pre-Colonial Inuit/Thule/Dorset Continuity & Norse Contact", "vectors": ["INU-VEC-0180"]},
                {"era": "1452-1810", "name": "Papal Bulls, First European-Inuit Abductions & Contact, 1670 HBC Charter & Bloody Falls", "vectors": [x["vector_id"] for x in chron if x["stratum"] == "S7_FIRST_COLONIZATION"]},
                {"era": "1811-1910", "name": "Red River, Seven Oaks, Scrip Dispossession, 1885 & Arctic Whaling", "vectors": [x["vector_id"] for x in chron if x["stratum"] == "S6_RED_RIVER_SCRIP"]},
                {"era": "1867-1940", "name": "Confederation, Rupert's Land/Arctic Annexations, 1924 Act & Re Eskimos", "vectors": [x["vector_id"] for x in chron if x["stratum"] == "S5_STATE_CONSOLIDATION"]},
                {"era": "1940-1985", "name": "Cold War DEW Line, High Arctic Relocations, Qimmiit, TB & Residential Schools", "vectors": [x["vector_id"] for x in chron if x["stratum"] == "S4_COLD_WAR_HARMS"]},
                {"era": "1957-2027", "name": "Arctic Mining Boom-Bust, Giant Mine, HBC 2025 & Baffinland 2026 CCAA", "vectors": [x["vector_id"] for x in chron if x["stratum"] == "S3_EXTRACTIVE_CORPORATE"]},
                {"era": "1971-2022", "name": "Modern Treaties, NLCA, Bill C-39 (1998), Truth Commissions & SCC Trilogy", "vectors": [x["vector_id"] for x in chron if x["stratum"] == "S2_MODERN_TREATIES"]},
                {"era": "2023-2027", "name": "Bill C-5, Devolution, Vatican Repudiation & Bill C-39 (2026) Override Era", "vectors": [x["vector_id"] for x in chron if x["stratum"] == "S1_BILL_C39_MODERN"]},
            ],
        }
    }))

    write_text_lf(KNOW_DIR / "bill-c39-double-anchor-analysis.yaml", dump_yaml({
        "bill_c39_double_anchor": {
            "generated": GENERATED_DATE,
            "anchor_2026": {
                "citation": "Bill C-39, Building Canada Strong Act, S.C. 2026, c. 36 (45th Parl., 1st Sess.)",
                "companion_statute": "Bill C-5, One Canadian Economy Act / Building Canada Act, S.C. 2025, c. 2 (20 days to Royal Assent 2025-06-26; NUN-SRC-008/042)",
                "first_reading": "2026-09-21",
                "second_reading": "2026-10-08 (Vote 178: 296-26)",
                "time_allocation": "2026-11-30 (Vote 210: 167-155; weekend committee sittings Nov. 21-22)",
                "report_stage": "Motion No. 137 (Division No. 221, Dec. 1, 2026 — moved Nov. 27 by Hon. Tim Hodgson, Energy & Natural Resources, seconded Hon. Stephen Fuhr): ONLY adopted motion (291-25, 10 paired; added 60-day CER Act completeness checks ss. 182.1/185.1); all 14 opposition amendments negatived",
                "nunavut_mp_and_senator_votes": {
                    "MP_Lori_Idlout_Nunavut_Liberal_caucus_2026": "Div. 221 Motion 137 = YEA; Div. 238 hoist = NAY; Div. 239 3rd reading (169-153) = YEA (NUN-SRC-062/063)",
                    "Sen_Nancy_Karetak_Lindell_Nunavut_ISG": "2nd reading (55-16-2, Dec. 10) = NAY; Dec. 15 3rd-reading amendments (incl. Galvez cl. 103) = YEA; final 3rd reading (58-21-4 abstentions, Dec. 16) = NAY (NUN-SRC-064/065)",
                },
                "house_third_reading": "2026-12-03 (Div. 239: 169-153; hoist Div. 238: 153-169; Journals No. 178)",
                "senate_appa_interim_report": "2026-12-10 — More Than a Checkbox",
                "senate_third_reading": "2026-12-16 (58 Yeas, 21 Nays, 4 Abstentions; unamended; Nunavut Sen. Nancy Karetak-Lindell voted NAY)",
                "royal_assent": "2026-12-16",
                "local_artifacts": ["NUN-SRC-007", "NUN-SRC-041", "NUN-SRC-062", "NUN-SRC-063", "NUN-SRC-064", "NUN-SRC-065", "NUN-SRC-066"],
                "verbatim_forensic_counts_sc2026_c36": {
                    "chars": 468018,
                    "inuit_actual": 0,
                    "metis": 0,
                    "nunavut": 1,
                    "nuppaa_arctic_modern_treaty_undrip_derogat": 0,
                    "section_35_nbsp_safe": 34,
                    "indigenous_consent": 1,
                    "statutory_instruments_act_mentions": 27,
                    "federal_courts_act_mentions": 7,
                    "region_of_national_interest_total": 25,
                },
                "coming_into_force_provisions": {
                    "IMMEDIATE_2026_12_16": "s. 92 (IAA coord. w/ 2019 c. 28), Part 1 Divs. 4-7 (CNWA, CEPA 1999, SARA, Fisheries Act), Part 2 Divs. 1/5/6/7, Part 3 Divs. 1/4",
                    "s_93_iaa_div1_except_s92": "Order in Council (monitor Canada Gazette Part II)",
                    "s_117_bca_ss94_113_and_fca_ss114_115": "Order in Council (s. 115(1) retroactively transfers pending FC JRs to FCA!)",
                    "s_158_cer_act_div3": "Order in Council (incl. s. 156 FCA s. 28(1)(g))",
                    "ss_214_260_288_303": "Order in Council (CTA, Marine Act, Marine Liability, Digital Trade)",
                    "s_356_part3_div2": "180th day after Royal Assent (2027-06-14)",
                    "s_358_labour_code_medical_leave": "Order in Council",
                },
                "key_mechanisms": [
                    "Part 1 Div. 1 (IAA, ss. 2-93): repeals integrated review panels (s. 3(1), ss. 35-40, s. 45); bars CNSC panel referrals (s. 36.1); 365-day study cap (s. 19(1)); 300-day panel cap (s. 32); s. 71 (IAA s. 108) immunity over disclosed Indigenous knowledge; s. 76 (IAA s. 116) SIA bypass; s. 77 (IAA s. 119) consent w/ fairness override; s. 91 (Schedule 5); s. 116(1)(c) (new IAA s. 59.4) strips Schedule 5 safeguards from BCA/Region-of-National-Interest projects!",
                    "Part 1 Div. 2 (ss. 8.2-8.7): 1-year target, s. 8.3(1) deemed favourable findings, s. 8.2(7) subjective Minister satisfaction, s. 8.2(8)/8.4(11) SIA bypass, blank Schedule 3 Regions of National Interest",
                    "ss. 114-115 (and s. 156 CER Act): Federal Courts Act s. 28(1)(a)/(g) direct FCA review + s. 115(1) retroactive transfer of pending Trial Division JRs",
                    "Part 2: Keep Canada Moving — transportation, ports, trade corridors (excl. Nunavut laws from 'federal law' in digital trade)",
                    "Part 3: Canada Strong for All — Canada Labour Code strike-intervention powers",
                ],
                "temporal_collisions": [
                    "105 days before Baffinland CCAA stay expiry (2027-03-31)",
                    "106 days before target Nunavut Devolution transfer (2027-04-01)",
                ],
                "rebuttal_compendium": "03_Motions_and_Briefs/06_Bill_C39_SC2026_c36_Exhaustive_Inuit_Defense_and_Rebuttal_Compendium.{md,docx}",
                "addendum": "03_Motions_and_Briefs/07_Bill_C39_SC2026_c36_IAA_Div1_CIF_and_Parliamentary_Record_Addendum.{md,docx}",
                "litigation_caveat": "Per Mikisew Cree (2018), target executive Orders in Council, designations, regulations & permits — NOT parliamentary enactment alone; file s. 28(1)(a) BCA OIC challenges in Federal Court of Appeal once ss. 114-115 are proclaimed.",
            },
            "anchor_1998": {
                "citation": "Bill C-39, An Act to amend the Nunavut Act and the Constitution Act, 1867, S.C. 1998, c. 15 (36th Parl., 1st Sess.)",
                "royal_assent": "1998-06-11",
                "part_2": "Constitution Act, 1999 (Nunavut) — created Nunavut's single Senate seat & Commons seat",
                "local_artifact": "NUN-SRC-009",
                "historical_symmetry": "The Senate seat created by the 1998 Bill C-39 cast a dissenting NO vote (Sen. Karetak-Lindell) against the 2026 Bill C-39.",
            },
        }
    }))

    write_text_lf(KNOW_DIR / "corporate-lineage-graph.yaml", dump_yaml({
        "corporate_lineage_graph": {
            "generated": GENERATED_DATE,
            "chains": [
                {
                    "id": "CHAIN-HBC-NWC",
                    "title": "356-Year Fur-to-Grocery-to-CCAA Lineage (1670 -> 2025/2026)",
                    "nodes": [
                        "1670-05-02 HBC Royal Charter (Prince Rupert / Charles II -> 3.9M km²)",
                        "1779/1783 North West Company (Montreal Scots -> BMO/McGill capital)",
                        "1811 Selkirk Concession & 1816 Seven Oaks",
                        "1821 Forced HBC-NWC Merger (Fur Trade Act 1821)",
                        "1863 International Financial Society Buyout",
                        "1869-1870 Deed of Surrender (£300K + 1/20th Fertile Belt ~7M acres)",
                        "1885 Donald Smith (HBC + BMO + CPR) Batoche Bailout",
                        "1926/1936 HBC Absorbs Revillon Frères & Moravian Stores",
                        "1987 HBC Sells Northern Stores Div. -> The North West Company Inc. (Nutrition North Canada!)",
                        "2025-03-07 HBC CCAA Liquidation (ONSC, Osborne J.) & $18M Weston/Thomson Charter Auction",
                    ],
                },
                {
                    "id": "CHAIN-BAFFIN-MINING",
                    "title": "448-Year Baffin Island Boom-Bust Extraction Lineage (1576 -> 2026)",
                    "nodes": [
                        "1576-1578 Cathay Company / Martin Frobisher (pyrite bubble, Lok bankrupted, 3 Inuit abducted)",
                        "1820s-1910s Dundee/New England Arctic Whaling (Kekerten/Blacklead)",
                        "1976-2002 Nanisivik Lead-Zinc Mine (18% federal equity -> Naval Facility)",
                        "2015-2022 Baffinland Mary River Mine (ArcelorMittal / NIO / EMG; $1.4B Phase 2 rejected Nov. 2022)",
                        "2026-05-15 Baffinland CCAA (FTI Monitor, EDC DIP, Oaktree/Hartree 1st Secured; stay to 2027-03-31)",
                    ],
                },
                {
                    "id": "CHAIN-KIVALLIQ-KITIKMEOT-METALS",
                    "title": "Kivalliq, Kitikmeot & Cross-Arctic Mining Lineages (1948 -> 2026)",
                    "nodes": [
                        "1948-2004 Giant Mine (Royal Oak bankrupt -> $4.38B taxpayer arsenic remediation to 2038)",
                        "1957-1962 North Rankin Nickel Mine (first Inuit underground labor -> abrupt closure)",
                        "1970s-2016 Urangesellschaft -> AREVA -> Orano (Kiggavik uranium tenure persists)",
                        "1982-2002 Polaris (Cominco -> Teck); 1982-2005 Lupin (Echo Bay -> Kinross -> Mandalay)",
                        "Miramar -> Newmont -> TMAC -> Agnico Eagle (Meadowbank, Amaruq, Meliadine, Hope Bay)",
                        "Sabina Gold & Silver -> B2Gold (Back River / Goose)",
                        "MMG Ltd. (China Minmetals) Izok Corridor <-> Grays Bay Road & Port Proposal",
                        "Tahera -> Shear Diamonds (Jericho abandoned) & Peregrine -> De Beers (Chidliak)",
                        "Falconbridge -> Xstrata -> Glencore (Raglan, Nunavik) & Inco -> Vale (Voisey's Bay, Labrador)",
                    ],
                },
            ],
        }
    }))

    write_text_lf(KNOW_DIR / "legal-precedents.yaml", dump_yaml({
        "legal_precedents": {
            "generated": GENERATED_DATE,
            "note": "Exact neutral/reporter citations flagged where slip-opinion check is still PENDING_PRIMARY_SOURCE.",
            "canadian_cases": [
                {"case": "Reference re Eskimos", "citation": "[1939] S.C.R. 104", "vector": "INU-VEC-0132", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Calder v. Attorney-General of British Columbia", "citation": "[1973] S.C.R. 313", "vector": "INU-VEC-0052", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Hamlet of Baker Lake v. Minister of Indian Affairs", "citation": "[1980] 1 F.C. 518 (T.D.)", "vector": "INU-VEC-0079", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Guerin v. The Queen", "citation": "[1984] 2 S.C.R. 335", "vector": "INU-VEC-0053", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "R. v. Sparrow", "citation": "[1990] 1 S.C.R. 1075", "vector": "INU-VEC-0054", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Delgamuukw v. British Columbia", "citation": "[1997] 3 S.C.R. 1010", "vector": "INU-VEC-0057", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "R. v. Powley", "citation": "2003 SCC 43, [2003] 2 S.C.R. 207", "vector": "INU-VEC-0059", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Haida Nation v. B.C. (Minister of Forests)", "citation": "2004 SCC 73, [2004] 3 S.C.R. 511", "vector": "INU-VEC-0055", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Taku River Tlingit First Nation v. B.C.", "citation": "2004 SCC 74", "vector": "INU-VEC-0055", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Mikisew Cree First Nation v. Canada", "citation": "2005 SCC 69", "vector": "INU-VEC-0056", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Manitoba Metis Federation Inc. v. Canada (AG)", "citation": "2013 SCC 14, [2013] 1 S.C.R. 623", "vector": "INU-VEC-0058", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Tsilhqot'in Nation v. British Columbia", "citation": "2014 SCC 44", "vector": "INU-VEC-0057", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Daniels v. Canada (INAC)", "citation": "2016 SCC 12, [2016] 1 S.C.R. 99", "vector": "INU-VEC-0060", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Clyde River (Hamlet) v. Petroleum Geo-Services Inc.", "citation": "2017 SCC 40", "vector": "INU-VEC-0039", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Mikisew Cree First Nation v. Canada (GG in Council)", "citation": "2018 SCC (exact # PENDING_PRIMARY_SOURCE)", "vector": "INU-VEC-0056", "status": "PENDING_PRIMARY_SOURCE"},
                {"case": "Orphan Well Association v. Grant Thornton Ltd. (Redwater)", "citation": "2019 SCC 5", "vector": "INU-VEC-0076", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Yahey v. British Columbia", "citation": "2021 BCSC 1287", "vector": "INU-VEC-0077", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Reference re Impact Assessment Act", "citation": "2023 SCC 23", "vector": "INU-VEC-0013", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Ref. re Bill C-92 (Children, Youth and Families)", "citation": "2024 SCC 5", "vector": "INU-VEC-0022", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Dickson v. Vuntut Gwitchin First Nation", "citation": "2024 SCC 10", "vector": "INU-VEC-0018", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
                {"case": "Ontario (AG) v. Restoule", "citation": "2024 SCC 27", "vector": "INU-VEC-0019", "status": "CITATION_CONFIRMED_PENDING_LOCAL_PDF"},
            ],
            "international_instruments": [
                {"instrument": "UNDRIP", "citation": "G.A. Res. 61/295 (Sept. 13, 2007)", "vector": "INU-VEC-0043"},
                {"instrument": "ICCPR", "citation": "999 U.N.T.S. 171 (acceded 1976-05-19)", "vector": "INU-VEC-0211"},
                {"instrument": "ICESCR", "citation": "993 U.N.T.S. 3 (acceded 1976-05-19)", "vector": "INU-VEC-0211"},
                {"instrument": "ICERD & Gen. Rec. XXIII", "citation": "660 U.N.T.S. 195 (ratified 1970-10-14)", "vector": "INU-VEC-0212"},
                {"instrument": "ARSIWA (Arts. 14, 31-38)", "citation": "G.A. Res. 56/83 (2001)", "vector": "INU-VEC-0214"},
                {"instrument": "UNGA Res. 1803 (Natural Resources)", "citation": "G.A. Res. 1803 (XVII) (1962)", "vector": "INU-VEC-0214"},
                {"instrument": "Genocide Convention", "citation": "78 U.N.T.S. 277 (1948; Canada 1952)", "vector": "INU-VEC-0215"},
                {"instrument": "American Declaration / ADRIP", "citation": "OAS 1948 / 2016 (no ACHR ratification)", "vector": "INU-VEC-0213"},
                {"instrument": "ILO Convention No. 169", "citation": "1989 (NOT ratified by Canada)", "vector": "INU-VEC-0213"},
            ],
        }
    }))

    print(f"BUILT: {len(by_id)} vectors, {len(SHARD_MAP)} shards, {len(actor_rows)} distinct actor nodes, {sum(len(x['linked_vectors']) for x in by_id.values())//2} bidirectional edges, {cap_cnt} hash-linked vectors, {len(SECTORS)} sector crosswalks.")

if __name__ == "__main__":
    main()
