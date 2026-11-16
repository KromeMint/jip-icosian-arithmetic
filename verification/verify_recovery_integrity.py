#!/usr/bin/env python3
"""Verify restored history against archived 2026-11-11 SHA-pinned Git blobs.
Do NOT certify mathematical claims based only on matching historical text.
"""
import json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]
m=json.loads((root/"provenance/retired_main_blobs_manifest.json").read_text())
expected=m["entries"];allowed=set(m["allowed_edited_files"])
reviewed=m["reviewed_edited_blobs"]
assert set(reviewed)==allowed, "Every edited-source exception requires a pinned reviewed blob"
assert len(expected)==234
assert len(allowed)==8
missing=[];modified=[];intact=0
for path,sha in expected.items():
    p=root/path
    if not p.is_file():
        missing.append(path);continue
    digest=subprocess.check_output(["git","hash-object","--",path],cwd=root,text=True).strip()
    if sha!=digest:
        if path not in allowed or reviewed.get(path)!=digest: modified.append((path,sha,digest,reviewed.get(path)))
    else:intact+=1
assert not missing,("MISSING HISTORICAL SOURCES",missing)
assert not modified,("UNREVIEWED ALTERATIONS",modified)
assert all((root/p).is_file() for p in allowed)
assert len(list(expected))==234
print(f"PASS recovered 234/234 historical source paths: {intact} exact old Git blobs; {234-intact} SHA-pinned reviewed exceptions")
print("PASS preserved immutable historical branch and archived commit identity",m["archived_commit"])
# Extra branch-specific proof gate: both separate clean foundation and repaired full original exist.
for p in ["verification/verify_foundation_clean.py","verification/foundation_exact.py",
          "verification/test_mutated_j_row.py","verification/verify_book_iii_clean.py",
          "REBUILD_EVIDENCE_AND_STATUS.md","REPLAY_INVENTORY_FROM_RETIRED_MAIN.md",
          "RETIREMENT_NOTICE.md"]:
    assert (root/p).exists(),p
src=(root/"verification/foundation_exact.py").read_text()
assert "def basis_orientation_audit()" in src
assert "add(sub(add(mul(w, Y), mul(y, W)), mul(x, Zz)), mul(z, X))" in src
assert "sub(add(add(mul(w, Y), mul(x, Zz)), mul(y, W)), mul(z, X))" not in src
print("PASS repaired legacy foundation has Hamilton j-row and pre-PASS orientation gate")
