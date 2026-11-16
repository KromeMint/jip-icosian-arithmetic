#!/usr/bin/env python3
"""Repository-wide nonsemantic hygiene audit for rebuilt IAM corpus.

Checks *structure* and verification coverage. Does not certify mathematical
claims from Markdown, source comments, or historic PASS captions.
"""
import ast
import json
import re
from collections import Counter,defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
FILES=[p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
REL={p.relative_to(ROOT).as_posix() for p in FILES}
PY=sorted(p for p in FILES if p.suffix==".py" and p.parent.name=="verification")
DOCS=sorted(p for p in FILES if p.suffix==".md")
YAML=sorted(p for p in FILES if p.suffix in (".yml",".yaml") and ".github" in p.parts)
PROGRAMS={p.relative_to(ROOT).as_posix():p for p in PY}
WORKFLOWS={p.relative_to(ROOT).as_posix():p.read_text() for p in YAML}
EXPLICIT=set()
for text in WORKFLOWS.values():
    EXPLICIT.update(x for x in PROGRAMS if x in text)
INCLUSIONS={}
for path in PROGRAMS:
    INCLUSIONS[path]=sorted([k for k,v in WORKFLOWS.items() if path in v])
NOT_IN_CI=sorted(set(PROGRAMS)-EXPLICIT)
PARSE_ERRORS=[]
ASSERT_COUNTS={}
EARLY_PASS=[]
for name,p in PROGRAMS.items():
    try: tr=ast.parse(p.read_text(),filename=name)
    except SyntaxError as exc:
        PARSE_ERRORS.append({"path":name,"line":exc.lineno,"error":str(exc)})
        continue
    asserts=[node.lineno for node in ast.walk(tr) if isinstance(node,ast.Assert)]
    ASSERT_COUNTS[name]=len(asserts)
    prints=[node.lineno for node in ast.walk(tr)
            if isinstance(node,ast.Call) and isinstance(node.func,ast.Name)
            and node.func.id=="print" and node.args
            and isinstance(node.args[0],ast.Constant) and isinstance(node.args[0].value,str)
            and "PASS" in node.args[0].value.upper()]
    if prints and asserts and min(prints)<max(asserts):
        EARLY_PASS.append({"path":name,"first_pass_line":min(prints),"last_assert_line":max(asserts)})
# Links are checked only in authored README files. Historic sources may retain
# deliberately stale links and are reported separately rather than judged.
READMES=[p for p in DOCS if p.name=="README.md"]
BROKEN=[]
linkpat=re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
for p in READMES:
    rel=p.relative_to(ROOT).as_posix()
    body=p.read_text(encoding="utf-8")
    body=re.sub(r"```.*?```","",body,flags=re.S)
    for hit in linkpat.finditer(body):
        raw=hit.group(1).split(" ")[0].strip("<>")
        if not raw or raw.startswith(("#","https:","http:","mailto:","data:")):continue
        target=raw.split("#")[0].split("?")[0]
        if not target:continue
        resolved=(p.parent/target).resolve()
        try: candidate=resolved.relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            BROKEN.append({"file":rel,"target":raw,"reason":"escapes repository"})
            continue
        if candidate not in REL and not resolved.is_dir():
            BROKEN.append({"file":rel,"target":raw,"reason":"not found"})
SECTIONS=Counter("historical transcriptions" if "historical_transcriptions" in p.parts
                 else "seven-books" if "seven-books" in p.parts
                 else "other" for p in DOCS)
books={}
for i in range(1,8):
    base=ROOT/"seven-books"/"books"
    dirs=sorted(p for p in base.glob(f"{i:02d}-*") if p.is_dir()) if base.exists() else []
    if dirs:
        d=dirs[0]
        books[d.name]={"markdown_files":sum(1 for p in d.rglob("*.md")),
                       "non_readme_chapters":sum(1 for p in d.rglob("*.md") if p.name!="README.md")}
bridges={}
base=ROOT/"seven-books"/"bridges"
if base.exists():
    for d in sorted(p for p in base.iterdir() if p.is_dir()):
        bridges[d.name]=sum(1 for p in d.rglob("*.md") if p.name!="README.md")
result={
    "purpose":"Repository wiring, Markdown links and test-source coverage; NOT mathematical theorem certification",
    "tracked_files":len(FILES),
    "verification_programs":len(PROGRAMS),
    "ci_explicit_program_coverage":len(EXPLICIT),
    "not_executed_by_named_ci_workflows":NOT_IN_CI,
    "syntax_errors":PARSE_ERRORS,
    "assert_counts":ASSERT_COUNTS,
    "pass_print_before_last_assert":"Informational; a print can precede later gates",
    "pass_before_final_gate_candidates":EARLY_PASS,
    "broken_readme_links":BROKEN,
    "book_counts":books,
    "bridge_chapter_counts":bridges,
    "doc_counts":dict(SECTIONS),
}
print(json.dumps(result,indent=2))
assert not NOT_IN_CI, "One or more verifiers are missing from all CI job matrices"
assert not PARSE_ERRORS, "Unparseable Python verifier"
assert not BROKEN, "Broken relative links in active README files"
print("PASS repository wiring + active README relative links; NOT a proof of all claims")
