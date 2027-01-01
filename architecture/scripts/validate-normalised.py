import csv, pathlib, sys, collections, hashlib, json
out=pathlib.Path(sys.argv[1])
def read(name):
    with (out/name).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))
raw=read("supporting-relationship-candidates.csv")
groups=read("normalised-candidates.csv")
links=read("normalised-observations.csv")
assert len({r["relationship_id"] for r in groups})==len(groups)
byid={r["relationship_id"]:r for r in groups}
assert sorted(int(r["observation_index"]) for r in links)==list(range(1,len(raw)+1))
counts=collections.Counter()
for l in links:
    r=raw[int(l["observation_index"])-1]; g=byid[l["relationship_id"]]
    key=tuple(r[k] for k in ("baseline","path","kind","reference"))
    assert g["relationship_id"]==hashlib.sha256(json.dumps(key,ensure_ascii=False).encode()).hexdigest()
    assert (g["baseline"],g["source"],g["kind"],g["reference"])==key
    assert l["line"]==r["line"]
    counts[g["relationship_id"]]+=1
assert all(counts[g["relationship_id"]]==int(g["evidence_count"]) for g in groups)
assert all(g["verification"]=="lexical-unverified" for g in groups)
print("Normalisation conservation passed; semantic validation pending")
