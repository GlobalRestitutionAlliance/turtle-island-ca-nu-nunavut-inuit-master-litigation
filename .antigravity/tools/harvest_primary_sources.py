#!/usr/bin/env python3
"""
Phase F Primary Public Source Harvester for turtle-island-ca-nu-nunavut-inuit-master-litigation.
Follows CUBA_BASELINE_STANDARD.md §4 (Evidentiary Doctrine):
- Standard single HTTP GET; NO bypassing CAPTCHAs, anti-bot challenges, or 403 blocks.
- Saves raw HTTP 200 non-challenge artifacts to 03_Evidentiary_Exhibits/Immutable_Ledger/
  with FIPS 180-4 SHA-256 checksum and .meta.json sidecar.
- Every capture defaults to PUBLIC_CAPTURE_UNAUTHENTICATED (never VERIFIED).
- Failures and challenge pages are logged honestly as CAPTURE_FAILED / BLOCKED_CHALLENGE.
"""
import csv
import datetime
import hashlib
import json
import pathlib
import sys
import urllib.error
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
CSV_PATH = REPO_ROOT / "03_Evidentiary_Exhibits" / "PRIMARY_PUBLIC_SOURCES.csv"
LEDGER_DIR = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
INTAKE_LOG = REPO_ROOT / "03_Evidentiary_Exhibits" / "EVIDENCE_INTAKE_LOG.md"
CUSTODIAN = "Global Restitution Alliance Automated Phase-F Harvester (unauthenticated public capture)"

SOURCES = [
    ("NUN-SRC-001", "Library and Archives Canada — Search Portal", "https://library-archives.canada.ca/eng", "portal"),
    ("NUN-SRC-002", "Nunavut Tunngavik Incorporated (NTI)", "https://www.tunngavik.com/", "portal"),
    ("NUN-SRC-003", "Inuit Tapiriit Kanatami (ITK)", "https://www.itk.ca/", "portal"),
    ("NUN-SRC-004", "Qikiqtani Inuit Association (QIA) — QTC", "https://www.qia.ca/", "portal"),
    ("NUN-SRC-005", "Makivvik Corporation (Nunavik Inuit)", "https://www.makivvik.ca/", "portal"),
    ("NUN-SRC-006", "Nunavut Impact Review Board (NIRB)", "https://www.nirb.ca/", "portal"),
    ("NUN-SRC-007", "Parliament of Canada LEGISinfo — Bill C-39 (45-1, Building Canada Strong Act)", "https://www.parl.ca/legisinfo/en/bill/45-1/c-39", "legislation"),
    ("NUN-SRC-008", "Parliament of Canada LEGISinfo — Bill C-5 (45-1, One Canadian Economy Act)", "https://www.parl.ca/legisinfo/en/bill/45-1/c-5", "legislation"),
    ("NUN-SRC-009", "Parliament of Canada LEGISinfo — Bill C-39 (36-1, S.C. 1998, c. 15)", "https://www.parl.ca/legisinfo/en/bill/36-1/c-39", "legislation"),
    ("NUN-SRC-010", "Parliament of Canada LEGISinfo — Bill C-53 (44-1, Métis Self-Government)", "https://www.parl.ca/legisinfo/en/bill/44-1/c-53", "legislation"),
    ("NUN-SRC-011", "Justice Laws Canada — Nunavut Act (S.C. 1993, c. 28)", "https://laws-lois.justice.gc.ca/eng/acts/N-28.6/FullText.html", "statute"),
    ("NUN-SRC-012", "Justice Laws Canada — Nunavut Land Claims Agreement Act (S.C. 1993, c. 29)", "https://laws-lois.justice.gc.ca/eng/acts/N-28.7/FullText.html", "statute"),
    ("NUN-SRC-013", "Justice Laws Canada — Nunavut Planning and Project Assessment Act (S.C. 2013, c. 14)", "https://laws-lois.justice.gc.ca/eng/acts/N-28.75/FullText.html", "statute"),
    ("NUN-SRC-014", "Justice Laws Canada — UN Declaration on the Rights of Indigenous Peoples Act (S.C. 2021, c. 14)", "https://laws-lois.justice.gc.ca/eng/acts/U-2.2/FullText.html", "statute"),
    ("NUN-SRC-015", "Justice Laws Canada — Impact Assessment Act (S.C. 2019, c. 28, s. 1)", "https://laws-lois.justice.gc.ca/eng/acts/I-2.75/FullText.html", "statute"),
    ("NUN-SRC-016", "Justice Laws Canada — Indian Act (R.S.C., 1985, c. I-5)", "https://laws-lois.justice.gc.ca/eng/acts/I-5/FullText.html", "statute"),
    ("NUN-SRC-017", "Justice Laws Canada — Constitution Act, 1982 (s. 35)", "https://laws-lois.justice.gc.ca/eng/const/page-12.html", "constitution"),
    ("NUN-SRC-018", "Justice Laws Canada — Constitution Act, 1867 (s. 91(24))", "https://laws-lois.justice.gc.ca/eng/const/page-1.html", "constitution"),
    ("NUN-SRC-019", "Justice Laws Canada — Rupert's Land and North-Western Territory Order, 1870", "https://laws-lois.justice.gc.ca/eng/const/page-6.html", "constitution"),
    ("NUN-SRC-020", "Justice Laws Canada — Manitoba Act, 1870", "https://laws-lois.justice.gc.ca/eng/const/page-7.html", "constitution"),
    ("NUN-SRC-021", "Justice Laws Canada — Annual Statutes 1998, c. 15 (Bill C-39, 36-1)", "https://laws-lois.justice.gc.ca/eng/annualstatutes/1998_15/FullText.html", "statute"),
    ("NUN-SRC-022", "Justice Laws Canada — Royal Proclamation of 1763", "https://laws-lois.justice.gc.ca/eng/const/page-2.html", "constitution"),
    ("NUN-SRC-023", "Justice Laws Canada — Companies' Creditors Arrangement Act (R.S.C., 1985, c. C-36)", "https://laws-lois.justice.gc.ca/eng/acts/C-36/FullText.html", "statute"),
    ("NUN-SRC-024", "Justice Laws Canada — Fisheries Act (R.S.C., 1985, c. F-14)", "https://laws-lois.justice.gc.ca/eng/acts/F-14/FullText.html", "statute"),
    ("NUN-SRC-025", "Justice Laws Canada — Canadian Navigable Waters Act (R.S.C., 1985, c. N-22)", "https://laws-lois.justice.gc.ca/eng/acts/N-22/FullText.html", "statute"),
    ("NUN-SRC-026", "Vatican — Joint Statement on the Doctrine of Discovery (2023-03-30)", "https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2023/03/30/230330b.html", "ecclesiastical"),
    ("NUN-SRC-027", "OHCHR — International Covenant on Civil and Political Rights (ICCPR)", "https://www.ohchr.org/en/instruments-mechanisms/instruments/international-covenant-civil-and-political-rights", "treaty"),
    ("NUN-SRC-028", "OHCHR — International Covenant on Economic, Social and Cultural Rights (ICESCR)", "https://www.ohchr.org/en/instruments-mechanisms/instruments/international-covenant-economic-social-and-cultural-rights", "treaty"),
    ("NUN-SRC-029", "OHCHR — ICERD (Racial Discrimination Convention)", "https://www.ohchr.org/en/instruments-mechanisms/instruments/international-convention-elimination-all-forms-racial", "treaty"),
    ("NUN-SRC-030", "UN — Declaration on the Rights of Indigenous Peoples (UNDRIP, A/RES/61/295)", "https://social.desa.un.org/issues/indigenous-peoples/united-nations-declaration-on-the-rights-of-indigenous-peoples", "un_resolution"),
    ("NUN-SRC-031", "CIRNAC — Nunavut Devolution Agreement Portal", "https://www.rcaanc-cirnac.gc.ca/eng/1352398433161/1537552500877", "government"),
    ("NUN-SRC-032", "CIRNAC — High Arctic Relocation Apology (2010-08-18)", "https://www.rcaanc-cirnac.gc.ca/eng/1100100015402/1537468091529", "government"),
    ("NUN-SRC-033", "CIRNAC — Giant Mine Remediation Project", "https://www.rcaanc-cirnac.gc.ca/eng/1100100027364/1617811314823", "government"),
    ("NUN-SRC-034", "Prime Minister of Canada — Nunavut Devolution Agreement Release (2024-01-18)", "https://www.pm.gc.ca/en/news/news-releases/2024/01/18/nunavut-lands-and-resources-devolution-agreement-signed", "government"),
    ("NUN-SRC-035", "FTI Consulting — Baffinland CCAA Monitor Case Page", "https://cfcanada.fticonsulting.com/baffinland/", "insolvency_docket"),
    ("NUN-SRC-036", "National Centre for Truth and Reconciliation (NCTR)", "https://nctr.ca/", "archive"),
    ("NUN-SRC-037", "Standing Senate Committee on Indigenous Peoples (APPA)", "https://sencanada.ca/en/committees/APPA/", "parliamentary"),
    ("NUN-SRC-038", "Crown-Indigenous Relations — Bill C-39 & Building Canada Act Hub (verify)", "https://www.canada.ca/en/privy-council/campaigns/building-canada.html", "government"),
    ("NUN-SRC-039", "Justice Laws Canada — Nunavut Waters and Nunavut Surface Rights Tribunal Act (S.C. 2002, c. 10)", "https://laws-lois.justice.gc.ca/eng/acts/N-28.8/FullText.html", "statute"),
    ("NUN-SRC-040", "Justice Laws Canada — Canada Labour Code (R.S.C., 1985, c. L-2)", "https://laws-lois.justice.gc.ca/eng/acts/L-2/FullText.html", "statute"),
]

CHALLENGE_MARKERS = [
    b"cf-browser-verification",
    b"Checking your browser before accessing",
    b"g-recaptcha",
    b"hcaptcha",
    b"cf-turnstile",
    b"Access Denied - Sucuri",
    b"Just a moment...",
]

def looks_like_challenge(data: bytes) -> bool:
    head = data[:8192].lower()
    if len(data) < 40000:
        for m in CHALLENGE_MARKERS:
            if m.lower() in head:
                return True
    return False

def ext_from_ctype(ctype: str) -> str:
    ct = (ctype or "").lower()
    if "pdf" in ct:
        return ".pdf"
    if "json" in ct:
        return ".json"
    if "xml" in ct:
        return ".xml"
    if "plain" in ct:
        return ".txt"
    return ".html"

def fetch_one(src_id: str, name: str, url: str, stype: str):
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "GRA-Archival-Preservation/1.0 (+https://github.com/GlobalRestitutionAlliance; research-only)",
            "Accept": "text/html,application/pdf,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            status = resp.getcode()
            final_url = resp.geturl()
            ctype = resp.headers.get("Content-Type", "")
            headers_subset = {
                k: resp.headers.get(k)
                for k in ["Content-Type", "Content-Length", "Date", "Last-Modified", "ETag", "Server"]
                if resp.headers.get(k) is not None
            }
            data = resp.read(15 * 1024 * 1024)  # cap at 15 MB per file
    except urllib.error.HTTPError as e:
        return {
            "source_id": src_id, "portal_name": name, "url": url, "type": stype,
            "status": "CAPTURE_FAILED", "sha256": "", "bytes": 0,
            "notes": f"HTTP {e.code} {e.reason} at {ts}",
            "final_url": getattr(e, "url", url), "http_status": e.code, "captured_at": ts,
        }
    except Exception as e:
        return {
            "source_id": src_id, "portal_name": name, "url": url, "type": stype,
            "status": "CAPTURE_FAILED", "sha256": "", "bytes": 0,
            "notes": f"{type(e).__name__}: {str(e)[:160]} at {ts}",
            "final_url": url, "http_status": None, "captured_at": ts,
        }

    if looks_like_challenge(data):
        return {
            "source_id": src_id, "portal_name": name, "url": url, "type": stype,
            "status": "BLOCKED_CHALLENGE", "sha256": "", "bytes": len(data),
            "notes": f"Anti-bot/CAPTCHA challenge detected; skipped without bypass at {ts}",
            "final_url": final_url, "http_status": status, "captured_at": ts,
        }

    ext = ext_from_ctype(ctype)
    artifact = LEDGER_DIR / f"{src_id}{ext}"
    sha = hashlib.sha256(data).hexdigest()
    artifact.write_bytes(data)
    meta = {
        "source_id": src_id,
        "portal_name": name,
        "requested_url": url,
        "final_url": final_url,
        "http_status": status,
        "content_type": ctype,
        "bytes": len(data),
        "sha256": sha,
        "hash_algorithm": "SHA-256 (FIPS 180-4)",
        "captured_at": ts,
        "custodian": CUSTODIAN,
        "evidentiary_status": "PUBLIC_CAPTURE_UNAUTHENTICATED",
        "headers": headers_subset,
        "artifact_file": artifact.name,
    }
    meta_path = LEDGER_DIR / f"{src_id}.meta.json"
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return {
        "source_id": src_id, "portal_name": name, "url": url, "type": stype,
        "status": "PUBLIC_CAPTURE_UNAUTHENTICATED", "sha256": sha, "bytes": len(data),
        "notes": f"Saved {artifact.name} ({len(data)} B, HTTP {status}) at {ts}",
        "final_url": final_url, "http_status": status, "captured_at": ts,
    }

def main():
    LEDGER_DIR.mkdir(parents=True, exist_ok=True)
    results = []
    ok = fail = blocked = 0
    for src in SOURCES:
        res = fetch_one(*src)
        results.append(res)
        if res["status"] == "PUBLIC_CAPTURE_UNAUTHENTICATED":
            ok += 1
        elif res["status"] == "BLOCKED_CHALLENGE":
            blocked += 1
        else:
            fail += 1
        print(f"[{res['status']}] {res['source_id']} {res['bytes']}B - {res['portal_name'][:55]}", flush=True)

    with open(CSV_PATH, "w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["source_id", "portal_name", "url", "final_url", "type", "http_status", "bytes", "sha256", "status", "captured_at", "notes"],
            lineterminator="\n",
        )
        w.writeheader()
        for r in results:
            w.writerow({k: r.get(k, "") for k in w.fieldnames})

    ts_day = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")
    lines = [
        "# Evidence Intake Log — Inuit (Nunavut & Arctic) — Canada",
        "",
        "> All captures default to `PUBLIC_CAPTURE_UNAUTHENTICATED`. A capture is upgraded to `VERIFIED`",
        "> only with a local SHA-256-hashed artifact, sidecar metadata (URL, final URL, status, content-type,",
        "> bytes, captured_at, custodian, headers), and human custodial/counsel authentication.",
        "> Zero fabricated captures. Zero anti-bot/CAPTCHA bypasses.",
        "",
        f"**Phase F Run:** `{ts_day} UTC` — OK: **{ok}** | Failed: **{fail}** | Blocked/Challenge: **{blocked}** | Total attempted: **{len(results)}**",
        "",
        "| Timestamp (UTC) | Source ID | Title | HTTP | Bytes | Hash (SHA-256) | Status | Custodian |",
        "| :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- |",
        "| 2026-12-28 06:10 | (inception) | Scaffold initialized | — | — | — | `SCAFFOLD` | Maintainer Council |",
    ]
    for r in results:
        h = f"`{r['sha256'][:16]}...`" if r["sha256"] else "—"
        http_s = str(r["http_status"]) if r["http_status"] is not None else "ERR"
        lines.append(f"| {r['captured_at']} | `{r['source_id']}` | {r['portal_name']} | {http_s} | {r['bytes']} | {h} | `{r['status']}` | Automated Phase-F Harvester |")
    INTAKE_LOG.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"SUMMARY: OK={ok} FAIL={fail} BLOCKED={blocked} TOTAL={len(results)}")

if __name__ == "__main__":
    main()
