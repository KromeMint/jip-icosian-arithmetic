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
AUTHORED=[p for p in DOCS if "historical_transcriptions" not in p.parts]

BROKEN=[]
DUPLICATE_DIVERGENCE=[]
linkpat=re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
for p in AUTHORED:
    rel=p.relative_to(ROOT).as_posix()
    body=p.read_text(encoding="utf-8")
    body=re.sub(r"```.*?```","",body,flags=re.S)
    for hit in linkpat.finditer(body):
        raw=hit.group(1).split(" ")[0].strip("<>")
        if not raw or raw.startswith(("#","https:","http:","mailto:","data:")):continue
        # Mathematical expressions can look like Markdown [x](formula): require an explicit file extension or rooted relative path, never bare mathematical fraction expressions.
        if not (raw.startswith(("./","../","corpus/","verification/","seven-books/")) or re.search(r"\.(md|py|json|csv|yml|yaml|txt|html|svg|png|pdf|docx)(?:[#?].*)?$",raw,re.I)): continue
        target=raw.split("#")[0].split("?")[0]
        if not target:continue
        resolved=(p.parent/target).resolve()
        try: candidate=resolved.relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            BROKEN.append({"file":rel,"target":raw,"reason":"escapes repository"})
            continue
        if candidate not in REL and not resolved.is_dir():
            BROKEN.append({"file":rel,"target":raw,"reason":"not found"})
# Full-text chapter duplication: each duplicate may have one distinct scope preface.
# The subsequent complete mathematical body must stay byte-identical across books.
CHAPTERS=defaultdict(list)
for p in DOCS:
    if "seven-books" in p.parts and "chapters" in p.parts:
        CHAPTERS[p.name].append(p)
for title,paths in CHAPTERS.items():
    if len(paths)<2:continue
    bodies=[]
    for p in paths:
        data=p.read_text(encoding="utf-8")
        first,sep,body=data.partition("\n")
        if not sep:body=data
        bodies.append(body)
    if len(set(bodies))>1:
        DUPLICATE_DIVERGENCE.append({"chapter":title,"copies":[x.relative_to(ROOT).as_posix() for x in paths]})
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
    "broken_authored_markdown_links":BROKEN,
    "identical_duplicate_chapter_groups":sum(len(g)>1 for g in CHAPTERS.values())-len(DUPLICATE_DIVERGENCE),
    "divergent_duplicate_chapter_groups":DUPLICATE_DIVERGENCE,
    "book_counts":books,
    "bridge_chapter_counts":bridges,
    "doc_counts":dict(SECTIONS),
}
print(json.dumps(result,indent=2))
assert not NOT_IN_CI, "One or more verifiers are missing from all CI job matrices"
assert not PARSE_ERRORS, "Unparseable Python verifier"
assert not BROKEN, "Broken relative links in authored Markdown files"
assert not DUPLICATE_DIVERGENCE, "Shared mathematical chapter bodies have drifted across books"
print("PASS verifier CI wiring + authored documentation links + cross-book shared proof text; NOT a proof of all claims")
