#!/usr/bin/env python3
"""Audit canonical cuboctahedron face identities and oriented boundaries."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"cuboctahedron_oriented_incidence.json"
def audit():
 d=json.loads(DATA.read_text(encoding="utf-8")); vs={v["id"] for v in d["vertices"]}; es={e["id"]:e["vertices"] for e in d["edges"]}; fs=d["faces"]
 assert (len(vs),len(es),len(fs))==(12,24,14)
 assert sum(f["kind"]=="triangle" for f in fs)==8 and sum(f["kind"]=="square" for f in fs)==6
 for f in fs:
  assert len(f["vertices"])==(3 if f["kind"]=="triangle" else 4)
  bal={v:0 for v in vs}
  for x in f["signed_edges"]:
   a,b=x["from"],x["to"]; assert es[x["edge"]]==sorted([a,b])
   assert x["coefficient"]==(1 if a<b else -1)
   bal[a]-=x["coefficient"]; bal[b]+=x["coefficient"]
  assert all(v==0 for v in bal.values()),f["id"]
 deg={e:0 for e in es}
 for f in fs:
  for x in f["signed_edges"]: deg[x["edge"]]+=1
 assert set(deg.values())=={2}
 assert len(vs)-len(es)+len(fs)==2
 assert sum(len(f["vertices"]) for f in fs)==2*len(es)==48
 return {"status":"PASS","vertices":12,"edges":24,"faces":14,"triangles":8,"squares":6,"every_edge_in_two_faces":True,"boundary_squared_zero":True,"euler_characteristic":2,"stuart_panel_face_identity":"OPEN"}
if __name__=="__main__":
 print(json.dumps(audit(),indent=2,sort_keys=True))
