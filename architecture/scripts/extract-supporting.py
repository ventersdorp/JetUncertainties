#!/usr/bin/env python3
"""Read immutable Git objects; never execute analysed source."""
import argparse
import csv
import pathlib
import re
import subprocess
import tokenize
import io
import json

BASE = "bf6ab05c997284cf82d651a204b71d3e69ca5487"
def git(*args):
    return subprocess.check_output(["git", *args])

def write(out, name, header, rows):
    with (out / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def extract(path, source):
    ext = pathlib.PurePosixPath(path).suffix
    for n, line in enumerate(source.splitlines(), 1):
        s = line.strip()
        if not s or s.startswith(("#", "//", "/*", "*")) and not re.match(r"#\s*include\b", s):
            continue
        if ext == ".py":
            m = re.match(r"(?:from\s+([\w.]+)\s+import\b|import\s+(.+))", s)
            if m:
                for module in ([m[1]] if m[1] else [x.strip().split()[0] for x in m[2].split(",") if x.strip()]):
                    yield n, "python-import-candidate", module
        if ext in (".C", ".cpp", ".h", ".cxx"):
            m = re.match(r'#\s*include\s*[<"]([^>"]+)[>"]', s)
            if m:
                yield n, "include-candidate", m[1]
        if ext == ".config":
            m = re.match(r"([^:=]+?)\s*[:=]\s*(.*)", s)
            if m:
                yield n, "configuration-key-candidate", m[1].strip()
        if ext == ".sh":
            for m in re.finditer(r"\$(?:\{([A-Za-z_]\w*)\}|([A-Za-z_]\w*))", s):
                yield n, "shell-variable-candidate", m[1] or m[2]
            m = re.match(r"(?:python[23]?|root|bash|sh|source|g\+\+|Make\w+)\b", s)
            if m:
                yield n, "shell-command-candidate", m[0]
        for m in re.finditer(r'[\w./$+-]+\.(?:root|config|py|sh|C)\b', s):
            yield n, "resource-reference-candidate", m[0]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=pathlib.Path)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    records = git("ls-tree", "-rz", BASE, "--", "share", "testingMacros").split(b"\0")
    inventory, relationships, failures = [], [], []
    for record in records:
        if not record:
            continue
        meta, rawpath = record.split(b"\t", 1)
        mode, kind, sha = meta.decode().split()
        path = rawpath.decode("utf-8")
        if kind != "blob":
            continue
        ext = pathlib.PurePosixPath(path).suffix
        status = "binary-not-inspected" if ext == ".root" else "text-scanned"
        try:
            if ext != ".root":
                raw = git("cat-file", "blob", sha)
                if ext == ".py":
                    enc, _ = tokenize.detect_encoding(io.BytesIO(raw).readline)
                else:
                    enc = "utf-8"
                source = raw.decode(enc)
                relationships.extend((BASE, path, n, k, v, "lexical-unverified") for n,k,v in extract(path, source))
        except (UnicodeError, SyntaxError, subprocess.CalledProcessError) as e:
            status = "failed"
            failures.append((path, str(e)))
        inventory.append((BASE, path, mode, sha, ext, "unresolved", "unknown", status))
    write(args.out, "supporting-file-inventory.csv", ["baseline","path","mode","blob","extension","lifecycle","operational_status","scan_status"], inventory)
    write(args.out, "supporting-relationship-candidates.csv", ["baseline","path","line","kind","reference","status"], relationships)
    write(args.out, "extraction-failures.csv", ["path","error"], failures)
    print(json.dumps({"files":len(inventory),"candidates":len(relationships),"failures":len(failures)}, sort_keys=True))
    return bool(failures)

if __name__ == "__main__":
    raise SystemExit(main())
