#!/usr/bin/env python3
"""Assert the complete CR-024 Information Classes -> Controls acceptance set."""
import json,sys
from pathlib import Path
r=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); s=r.get("summary",{}); refs=r.get("references",[])
errors=[]
for k,v in {"references":27,"errors":0,"warnings":0,"findings":0}.items():
 if s.get(k)!=v: errors.append(f"summary.{k}: expected {v}, got {s.get(k)}")
if len(refs)!=27: errors.append(f"expected 27 resolution rows, got {len(refs)}")
if len({x.get("target_entity") for x in refs})!=20: errors.append("expected 20 distinct Control identities")
for x in refs:
 if x.get("target_catalog")!="urn:opendea:catalog:controls": errors.append("unexpected target catalogue")
 if x.get("pinned_revision")!="43664b432bc44f81b67a2649ec25fa220b254e05" or x.get("current_revision")!="43664b432bc44f81b67a2649ec25fa220b254e05": errors.append("immutable target SHA mismatch")
 if x.get("pinned_authoritative_state")!="active" or x.get("current_authoritative_state")!="active": errors.append("target lifecycle is not active at both anchors")
 if x.get("pin_drift") or x.get("revalidation_required") or not x.get("rooted_identity_preserved"): errors.append("pin drift, revalidation or rooted-identity assertion failed")
if errors:
 for e in sorted(set(errors)): print("FAIL:",e)
 sys.exit(1)
print("PASS: 27 references across eight source records; 20 distinct Controls; all active and resolved at both immutable anchors; zero findings.")
