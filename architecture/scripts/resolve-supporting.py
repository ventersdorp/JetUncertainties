import csv
import pathlib
import posixpath
import re
import sys
import subprocess
BASE="bf6ab05c997284cf82d651a204b71d3e69ca5487"
out=pathlib.Path(sys.argv[1])
def git(*args):
    return subprocess.check_output(["git",*args])
paths=set(git("ls-tree","-rz","--name-only",BASE).decode().strip("\0").split("\0"))
with (out/"supporting-relationship-candidates.csv").open(newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
keys={r["reference"] for r in rows if r["kind"]=="configuration-key-candidate"}
def resolve(row):
    ref=row["reference"]
    kind=row["kind"]
    if kind=="python-import-candidate":
        if ref.startswith("."):
            return [],"relative-import-unresolved"
        module=ref.replace(".","/")
        names=[module+".py",module+"/__init__.py"]
    elif kind in ("include-candidate","resource-reference-candidate"):
        if "$" in ref or ref.startswith("/"):
            return [],"environment-dependent"
        names=[ref]
    else:
        return [],"not-path-reference"
    direct=sorted({q for n in names for q in (posixpath.normpath(posixpath.join(posixpath.dirname(row["path"]),n)),n) if q in paths})
    if direct:
        return direct,"path-candidate" if len(direct)==1 else "ambiguous"
    suffix=sorted(q for q in paths if any(q.endswith("/"+n) for n in names))
    return suffix,"suffix-candidate" if len(suffix)==1 else "ambiguous" if suffix else "unresolved"
with (out/"resolved-reference-candidates.csv").open("w",newline="",encoding="utf-8") as f, (out/"unresolved-resources.csv").open("w",newline="",encoding="utf-8") as u:
    fields=["baseline","path","line","kind","reference","candidate_targets","resolution"]
    w,uw=csv.DictWriter(f,fields),csv.DictWriter(u,fields)
    w.writeheader(); uw.writeheader()
    for row in rows:
        targets,status=resolve(row)
        if status=="not-path-reference":
            continue
        result={k:row[k] for k in fields[:5]}
        result.update(candidate_targets=";".join(targets),resolution=status)
        w.writerow(result)
        if status not in ("path-candidate","suffix-candidate"):
            uw.writerow(result)
with (out/"configuration-consumer-candidates.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    w.writerow(["baseline","key","consumer_path","consumer_line","status"])
    for path in sorted(paths):
        if not path.startswith(("Root/","JetUncertainties/","util/","testingMacros/")) or pathlib.PurePosixPath(path).suffix not in (".cxx",".h",".C",".cpp",".py",".sh"):
            continue
        for n,line in enumerate(git("show",BASE+":"+path).decode("utf-8",errors="replace").splitlines(),1):
            for literal in re.findall(r'"([^"\n]+)"',line):
                if literal in keys:
                    w.writerow([BASE,literal,path,n,"literal-match-unverified"])
