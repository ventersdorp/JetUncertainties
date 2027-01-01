import csv
import pathlib
import subprocess
import sys
BASE="bf6ab05c997284cf82d651a204b71d3e69ca5487"
out=pathlib.Path(sys.argv[1])
def read(name):
    with (out/name).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))
def require(condition,message):
    if not condition:
        raise SystemExit(message)
inventory=read("supporting-file-inventory.csv")
expected={}
for entry in subprocess.check_output(["git","ls-tree","-rz",BASE,"--","share","testingMacros"]).split(b"\0"):
    if entry:
        meta,path=entry.split(b"\t",1)
        mode,kind,sha=meta.decode().split()
        if kind=="blob":
            expected[path.decode()]=(mode,sha)
require(len(inventory)==len(expected)==336,"EV02 count")
require({r["path"]:(r["mode"],r["blob"]) for r in inventory}==expected,"EV02 identity")
require(all(r["baseline"]==BASE for r in inventory),"EV01 baseline")
require(all(r["scan_status"] in ("text-scanned","binary-not-inspected") for r in inventory),"EV03 scan failures")
require(not read("extraction-failures.csv"),"EV03 failure register")
require(sum(r["scan_status"]=="binary-not-inspected" for r in inventory)==7,"EV04 count")
require(all((r["extension"]==".root")==(r["scan_status"]=="binary-not-inspected") for r in inventory),"EV04 identity")
lines={}
for row in read("supporting-relationship-candidates.csv"):
    path=row["path"]
    require(row["baseline"]==BASE and path in expected,"EV01/05 source identity")
    if path not in lines:
        lines[path]=len(subprocess.check_output(["git","show",BASE+":"+path]).splitlines())
    require(1<=int(row["line"])<=lines[path],"EV05 line range")
print("EV01-EV05 structural checks passed; semantic validation pending")
