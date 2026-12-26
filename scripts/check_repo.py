#!/usr/bin/env python3
"""Lightweight checks for the CERCALO mockup + docs repository."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = [
 "README.md","README.it.md","LICENSE","CONTRIBUTING.md","CODE_OF_CONDUCT.md",
 "SECURITY.md","SUPPORT.md","CHANGELOG.md","CITATION.cff",".gitignore",
 ".editorconfig",".env.example","docker-compose.yml","index.html",".nojekyll",
 ".github/dependabot.yml",".github/workflows/ci.yml",".github/PULL_REQUEST_TEMPLATE.md",
 ".github/ISSUE_TEMPLATE/bug_report.yml",".github/ISSUE_TEMPLATE/feature_request.yml",
 ".github/ISSUE_TEMPLATE/connector_request.yml",".github/ISSUE_TEMPLATE/config.yml",
 "docs/PRODUCT_SPEC.md","docs/ARCHITECTURE.md","docs/BYOK_AI_ENGINES.md",
 "docs/PORTAL_CONNECTORS.md","docs/PRIVACY_AND_SECURITY.md","docs/ROADMAP.md",
 "docs/FAQ.md","docs/GITHUB_PUBLISHING.md","mockup/index.html","mockup/README.md",
 "docs/assets/01-connect-ai-engine.png","docs/assets/02-search-request.png",
 "docs/assets/03-ai-at-work-results.png","docs/assets/04-mobile-hunt.png",
 "prompts/README.md","prompts/intent_extraction.md","prompts/variants_and_translations.md",
 "prompts/listing_matching.md","prompts/risk_and_cost.md","prompts/seller_message.md",
 "connectors/README.md","connectors/TEMPLATE.md",
 "examples/search-request.example.json","examples/results.example.json","examples/hunt.example.json",
 "examples/outputs/confronto-risultati.example.md","examples/outputs/domande-venditore.example.md",
 "examples/outputs/piano-acquisto-sicuro.example.md","apps/web/README.md",
 "packages/core/README.md","packages/ai-providers/README.md",
]
errors=[]
for rel in REQUIRED:
    if not (ROOT/rel).is_file(): errors.append(f"missing required file: {rel}")
for path in ROOT.rglob("*.json"):
    if ".git" in path.parts: continue
    try: json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc: errors.append(f"invalid JSON {path.relative_to(ROOT)}: {exc}")
try:
    import yaml
except ImportError:
    yaml=None
if yaml:
    for path in list(ROOT.rglob("*.yml"))+list(ROOT.rglob("*.yaml"))+list(ROOT.rglob("*.cff")):
        if ".git" in path.parts: continue
        try: yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc: errors.append(f"invalid YAML {path.relative_to(ROOT)}: {exc}")
link_re=re.compile(r"\[[^\]]*\]\(([^)]+)\)")
for path in ROOT.rglob("*.md"):
    if ".git" in path.parts: continue
    for target in link_re.findall(path.read_text(encoding="utf-8")):
        target=target.strip().split("#")[0].split(" ")[0]
        if not target or target.startswith(("http://","https://","mailto:")): continue
        if not (path.parent/target).resolve().exists():
            errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")
secret_re=re.compile(r"sk-(or-v1-)?[A-Za-z0-9]{20,}")
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts or path.suffix in {".png",".jpg",".zip"}: continue
    try: text=path.read_text(encoding="utf-8",errors="ignore")
    except OSError: continue
    if secret_re.search(text): errors.append(f"possible real API key in {path.relative_to(ROOT)}")
if errors:
    print("FAILED:")
    for e in errors: print(" -",e)
    sys.exit(1)
print("All repository checks passed.")
