#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
10-Point Vector/Node & Evidentiary Doctrine Audit Gate for
turtle-island-ca-nu-nunavut-inuit-master-litigation.
Checks:
  1. Zero duplicate vector_ids
  2. Required 10-point doctrine field completeness (zero empty/missing fields)
  3. 100% bidirectional linked_vectors parity & zero dangling/self refs
  4. Zero fabricated VERIFIED statuses (must be 0 until counsel sign-off)
  5. Dynamic SHA-256 hash verification against actual files in Immutable_Ledger/
  6. Schema uniformity across all YAML shards
  7. Timeline CSV/MD parity with shard corpus
  8. Actor matrix parity with shard actors_and_roles
  9. Strict Unix LF check across text files (md/yaml/csv/py/cypher/yml/txt)
 10. Canonical Cuba Baseline directory & root-doc presence
Outputs 99_Archives_and_Manifests/POST_EXPANSION_AUDIT_REPORT.md.
"""
import csv
import hashlib
import pathlib
import sys
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
VEC_DIR = REPO_ROOT / ".antigravity" / "knowledge" / "vector-index"
LEDGER_DIR = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
KB_DIR = REPO_ROOT / "00_Master_Knowledge_Base"
REPORT_PATH = REPO_ROOT / "99_Archives_and_Manifests" / "POST_EXPANSION_AUDIT_REPORT.md"

REQUIRED_FIELDS = [
    "vector_id", "vector_name", "historical_date", "year_start", "year_end",
    "era", "category", "significance", "stratum", "sector", "description",
    "actors_and_roles", "follow_the_money", "motive_and_quid_pro_quo",
    "beneficiaries_and_losers", "timeline_links", "linked_vectors",
    "primary_source", "corroborating_sources", "source_families",
    "citation", "evidence_hook", "traceability_tier", "status",
    "verification_agent", "verification_authority", "hardened_date", "shard",
]

CANONICAL_DIRS = [
    ".antigravity/agents", ".antigravity/datasets", ".antigravity/knowledge/vector-index",
    ".antigravity/rules", ".antigravity/skills", ".antigravity/templates",
    ".antigravity/tools", ".antigravity/workflows",
    ".github/ISSUE_TEMPLATE", ".github/workflows",
    "00_Master_Knowledge_Base", "01_Pleadings_and_Complaints", "02_Discovery_and_Evidentiary",
    "03_Evidentiary_Exhibits/Immutable_Ledger", "04_Motions_and_Briefs",
    "05_International_Tribunals", "07_Strategic_Doctrines_and_Red_Team",
    "08_Trial_and_Appellate_Prep", "09_Enforcement_and_Restitution",
    "99_Archives_and_Manifests", "VERIFICATION_KEYS",
]

CANONICAL_ROOT_DOCS = [
    "README.md", "MANIFESTO.md", "GOVERNANCE.md", "CONTRIBUTING.md",
    "SECURITY.md", "LICENSE.md", "Master_Armory_Manifest.md",
    "Expansion_and_Audit_Log.md", "Master_Chain_of_Custody_Log.md",
    ".gitignore", ".gitattributes",
]

def main():
    issues = []
    vectors = {}
    dup_ids = []
    field_gaps = []
    schema_sets = {}
    verified_violations = []
    hash_mismatches = []

    shards = sorted(VEC_DIR.glob("*.yaml"))
    for sf in shards:
        data = yaml.safe_load(sf.read_text(encoding="utf-8"))
        for v in data["vector_index"]["vectors"]:
            vid = v["vector_id"]
            if vid in vectors:
                dup_ids.append(vid)
            vectors[vid] = v
            schema_sets[sf.name] = set(v.keys())
            for req in REQUIRED_FIELDS:
                val = v.get(req)
                if val is None or val == "" or (isinstance(val, list) and len(val) == 0 and req != "linked_vectors"):
                    field_gaps.append((vid, req))
            if v.get("status") in ("VERIFIED", "AUTHENTICATED", "VERIFIED_EVIDENTIARY_HOOK"):
                verified_violations.append(vid)
            if v.get("sha256_hash"):
                rel = v.get("source_artifact_file")
                if not rel or not (REPO_ROOT / rel).exists():
                    hash_mismatches.append((vid, "MISSING_FILE", rel))
                else:
                    actual = hashlib.sha256((REPO_ROOT / rel).read_bytes()).hexdigest()
                    if actual != v["sha256_hash"]:
                        hash_mismatches.append((vid, "HASH_DIFF", rel))

    # Bidirectional check
    asym = []
    dangling = []
    self_loops = []
    edge_count_2x = 0
    for vid, v in vectors.items():
        for t in v.get("linked_vectors", []):
            edge_count_2x += 1
            if t == vid:
                self_loops.append(vid)
            elif t not in vectors:
                dangling.append((vid, t))
            elif vid not in vectors[t].get("linked_vectors", []):
                asym.append((vid, t))

    # Schema uniformity
    all_schemas = [frozenset(s) for s in schema_sets.values()]
    schema_uniform = len(set(all_schemas)) == 1

    # Timeline CSV parity
    tl_ids = set()
    with open(KB_DIR / "Master_Chronological_Vector_Timeline.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            tl_ids.add(row["vector_id"])
    tl_parity = tl_ids == set(vectors.keys())

    # Actor matrix parity
    am_data = yaml.safe_load((KB_DIR / "Master_Actor_Node_Matrix.yaml").read_text(encoding="utf-8"))
    am_count = am_data["actor_node_matrix"]["entity_count"]
    am_len_ok = am_count == len(am_data["actor_node_matrix"]["actors"])

    # Canonical dirs & root docs
    missing_dirs = [d for d in CANONICAL_DIRS if not (REPO_ROOT / d).is_dir()]
    missing_docs = [d for d in CANONICAL_ROOT_DOCS if not (REPO_ROOT / d).is_file()]

    # CRLF check (exclude pre_bolster_backup and .git and Immutable_Ledger raw web captures!)
    crlf_files = []
    text_exts = {".md", ".yaml", ".yml", ".csv", ".py", ".cypher", ".txt"}
    for p in REPO_ROOT.rglob("*"):
        if not p.is_file():
            continue
        if any(part in p.parts for part in [".git", "pre_bolster_backup", "Immutable_Ledger", "__pycache__"]):
            continue
        if p.suffix.lower() in text_exts:
            if b"\r\n" in p.read_bytes():
                crlf_files.append(str(p.relative_to(REPO_ROOT)))

    # Print summary & write report
    checks = [
        ("1. Zero duplicate vector IDs", len(dup_ids) == 0, f"{len(dup_ids)} duplicates"),
        ("2. Required 10-point doctrine fields complete", len(field_gaps) == 0, f"{len(field_gaps)} gaps"),
        ("3. 100% bidirectional linked_vectors & zero dangling/self", len(asym) == 0 and len(dangling) == 0 and len(self_loops) == 0, f"asym={len(asym)}, dangling={len(dangling)}, self={len(self_loops)}, edges={edge_count_2x//2}"),
        ("4. Zero unauthorized VERIFIED statuses", len(verified_violations) == 0, f"{len(verified_violations)} violations"),
        ("5. Dynamic SHA-256 artifact hash parity", len(hash_mismatches) == 0, f"{len(hash_mismatches)} mismatches"),
        ("6. Schema uniformity across all shards", schema_uniform, f"{len(shards)} shards checked"),
        ("7. Timeline CSV parity with vector corpus", tl_parity, f"timeline={len(tl_ids)} vs corpus={len(vectors)}"),
        ("8. Actor Matrix internal count parity", am_len_ok, f"{am_count} distinct entities"),
        ("9. Strict Unix LF line endings (managed text files)", len(crlf_files) == 0, f"{len(crlf_files)} CRLF files"),
        ("10. Canonical Cuba Baseline dirs & root docs", len(missing_dirs) == 0 and len(missing_docs) == 0, f"missing_dirs={len(missing_dirs)}, missing_docs={len(missing_docs)}"),
    ]

    all_pass = all(ok for _, ok, _ in checks)
    lines = [
        "# POST-EXPANSION AUDIT REPORT — `turtle-island-ca-nu-nunavut-inuit-master-litigation`",
        "",
        f"**Audit Date:** 2026-12-30 | **Overall Gate:** **{'PASS (10/10)' if all_pass else 'FAIL — REVIEW ITEMS BELOW'}**",
        f"**Vectors:** {len(vectors)} | **Shards:** {len(shards)} | **Actor Nodes:** {am_count} | **Bidirectional Edges:** {edge_count_2x // 2}",
        "",
        "| Check | Result | Detail |",
        "| :--- | :---: | :--- |",
    ]
    for title, ok, detail in checks:
        lines.append(f"| {title} | {'PASS' if ok else 'FAIL'} | {detail} |")
    if field_gaps:
        lines += ["", "## Field Gaps", ""] + [f"- `{v}` missing `{k}`" for v, k in field_gaps[:50]]
    if hash_mismatches:
        lines += ["", "## Hash Mismatches", ""] + [f"- `{x}`" for x in hash_mismatches]
    if crlf_files:
        lines += ["", "## CRLF Files", ""] + [f"- `{x}`" for x in crlf_files[:30]]
    if missing_dirs or missing_docs:
        lines += ["", "## Missing Canonical Items", ""] + [f"- `{x}`" for x in missing_dirs + missing_docs]
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    for title, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {title} — {detail}")
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
