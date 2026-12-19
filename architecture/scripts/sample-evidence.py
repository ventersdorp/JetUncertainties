import csv, hashlib, pathlib, sys, json
out=pathlib.Path(sys.argv[1])
seed="CP11-20261219-v1"
def read(name):
    with (out/name).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))
strata=["python-import-candidate","include-candidate","shell-command-candidate","configuration-key-candidate","resource-reference-candidate"]
raw=read("supporting-relationship-candidates.csv")
pops={k:[(i,r["path"],r["line"],r["reference"]) for i,r in enumerate(raw,1) if r["kind"]==k] for k in strata}
pops["configuration-consumer"]=[(i,r["consumer_path"],r["consumer_line"],r["key"]) for i,r in enumerate(read("configuration-consumer-candidates.csv"),1)]
with (out/"precision-sample.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["stratum","index","path","line","reference","verdict","rationale"])
    for k,p in pops.items():
        ranked=sorted(p,key=lambda x:hashlib.sha256(json.dumps([seed,k,x]).encode()).hexdigest())
        for row in ranked[:30]:
            w.writerow([k,*row,"pending",""])
print(json.dumps({"seed":seed,"population":{k:len(v) for k,v in pops.items()},"sample":sum(min(30,len(v)) for v in pops.values())}))
