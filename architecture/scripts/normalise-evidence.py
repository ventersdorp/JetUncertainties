import csv, hashlib, json, pathlib, sys
from collections import defaultdict
out=pathlib.Path(sys.argv[1])
def read(name):
    with (out/name).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))
def write(name, fields, rows):
    with (out/name).open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(fields); w.writerows(rows)
groups=defaultdict(list)
for i,r in enumerate(read("supporting-relationship-candidates.csv"),1):
    key=tuple(r[k] for k in ("baseline","path","kind","reference"))
    groups[key].append((i,r["line"]))
records=[]; links=[]
for key,obs in sorted(groups.items()):
    rid=hashlib.sha256(json.dumps(key,ensure_ascii=False).encode()).hexdigest()
    records.append((rid,*key,len(obs),"lexical-unverified","unresolved","unknown"))
    links.extend((rid,i,line) for i,line in obs)
write("normalised-candidates.csv",["relationship_id","baseline","source","kind","reference","evidence_count","verification","lifecycle","operational_status"],records)
write("normalised-observations.csv",["relationship_id","observation_index","line"],links)
print(json.dumps({"normalised_groups":len(records),"observations":len(links)}))
