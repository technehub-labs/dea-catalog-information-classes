#!/usr/bin/env python3
"""Gate 10: validate CR-024 embedded Control references (CR-IC-CAT-14).

InformationClass records own the one-way mandated_controls relationship.
The five-field catalog_ref is the sole cross-catalogue target assertion;
the obligation text remains local to the InformationClass record.
"""
from __future__ import annotations
import glob, re, sys
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parent.parent
PATTERN="entities/v1-alpha/**/*.yaml"
ID_RE=re.compile(r"^dea:control-[a-z0-9-]+$")
CATALOG="urn:opendea:catalog:controls"
PIN="git-43664b432bc44f81b67a2649ec25fa220b254e05"
KEYS={"catalog","pinned_version","entity_id","lifecycle_status","role"}

def main():
    findings=[]; refs=set(); count=0
    for raw in sorted(glob.glob(str(ROOT/PATTERN),recursive=True)):
        path=Path(raw)
        if path.name=="README.md": continue
        try: doc=yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as e:
            findings.append(f"{path}: YAML parse error: {e}"); continue
        if doc.get("type")!="InformationClass": continue
        for i,entry in enumerate(doc.get("mandated_controls") or []):
            count+=1
            ref=entry.get("catalog_ref") if isinstance(entry,dict) else None
            if not isinstance(ref,dict) or set(ref)!=KEYS:
                findings.append(f"{doc.get('id')}: mandated_controls[{i}] must contain exactly one five-field catalog_ref"); continue
            if ref.get("catalog")!=CATALOG or ref.get("pinned_version")!=PIN:
                findings.append(f"{doc.get('id')}: mandated_controls[{i}] has an unapproved Controls scope or pin")
            eid=ref.get("entity_id","")
            if not isinstance(eid,str) or not ID_RE.fullmatch(eid):
                findings.append(f"{doc.get('id')}: mandated_controls[{i}] has invalid Control identity {eid!r}")
            if ref.get("lifecycle_status")!="active" or ref.get("role")!="guardrail":
                findings.append(f"{doc.get('id')}: mandated_controls[{i}] must declare active/guardrail")
            if not str(entry.get("requirement") or "").strip():
                findings.append(f"{doc.get('id')}: mandated_controls[{i}] has no obligation text")
            refs.add(eid)
    print(f"InformationClass relationship instances: {count}")
    print(f"Distinct Control identities: {len(refs)}")
    if count!=27: findings.append(f"expected 27 preserved relationship instances, found {count}")
    if len(refs)!=20: findings.append(f"expected 20 distinct Control identities, found {len(refs)}")
    if findings:
        for item in findings: print("FAIL:",item)
    else: print("OK: all InformationClass-owned Control references conform")
    print(f"Findings: {len(findings)}")
    return 1 if findings else 0
if __name__=="__main__": sys.exit(main())
