# 2. Setup: headers and ccspy

Two sessions, each 30 minutes of work and a 15-minute review. Do them once.

## Why this is needed

To analyse C++, Sonargraph must know, for each file, which folders hold its headers and which switches (*macros*) were set. **ccspy** records that. It sits in front of the compiler, writes down the options, then passes them on.

JetUncertainties has an extra problem: its headers come from the ATLAS framework, which has no normal Mac installer. The solution is to copy just the headers out of the ATLAS Docker image, then check each file with the Mac's own compiler through ccspy.

```
capture.sh  →  ccspy  →  clang++ (checks the file)
                 ↓
        31 small text files  →  Sonargraph
```

You do **not** need Go, Homebrew, CMake or ROOT.

## Terminal basics

- Open it: press **Cmd + Space**, type `Terminal`, press **Return**.
- Copy a command from a grey box, paste with **Cmd + V**, press **Return**.
- `~` means your home folder.
- No message usually means success.
- To stop something, press **Ctrl + C**.

---

## Setup A: tools and headers (30 + 15 min)

**Goal:** ccspy runs, and the headers are on your Mac.

### Step 1. Check Apple's compiler (2 min)

```bash
/usr/bin/clang++ --version
```

Example result: `Apple clang version …`. If a window offers to install *command line developer tools*, click **Install**, wait, then repeat.

### Step 2. Check the source code is there (1 min)

```bash
ls ~/dev/JetUncertainties
```

Example result includes `JetUncertainties`, `Root`, `src` and `util`. If you see "No such file", run:

```bash
mkdir -p ~/dev && git clone https://github.com/ventersdorp/JetUncertainties.git ~/dev/JetUncertainties
```

### Step 3. Make a separate work folder and fetch these files (3 min)

Run these one at a time:

```bash
mkdir -p ~/dev/jetunc-sonargraph/bin ~/dev/jetunc-sonargraph/guide
```
```bash
git -C ~/dev/JetUncertainties fetch origin analysis
```
```bash
git -C ~/dev/JetUncertainties archive FETCH_HEAD:analysis/sonarGraph | tar -x -C ~/dev/jetunc-sonargraph/guide
```
```bash
ls ~/dev/jetunc-sonargraph/guide/scripts
```

Example result: `capture.sh`, `fetch-headers.sh`, `include-packages.txt`, `jetunc-layers.arc`.

The three commands make two folders, download the `analysis` branch, and unpack this guide. They do not switch the branch you are working on.

### Step 4. Install ccspy (3 min)

ccspy comes with Sonargraph, but the copy inside the app is not marked as runnable. Make your own copy and mark it:

```bash
cp /Applications/Sonargraph.app/Contents/Eclipse/bin/ccspy ~/dev/jetunc-sonargraph/bin/ccspy
```
```bash
chmod +x ~/dev/jetunc-sonargraph/bin/ccspy
```

`cp` copies; `chmod +x` means "allow this to run". Neither prints anything when it works.

Example check: `ls -l ~/dev/jetunc-sonargraph/bin` shows a line starting `-r-x` or `-rwx`. The `x` means runnable.

### Step 5. Test ccspy (2 min)

```bash
~/dev/jetunc-sonargraph/bin/ccspy
```

Expected: `ccspy requires at least one parameter`. **This message means it works.**

If macOS blocks it, run this once and test again:

```bash
xattr -d com.apple.quarantine ~/dev/jetunc-sonargraph/bin/ccspy
```

If it is still blocked on a work-managed Mac, ask your IT team to allow it.

### Step 6. Copy the headers (15 min, mostly waiting)

1. Open **Docker** from Applications. Wait until it says the engine is running. Example: the whale icon in the top menu bar stops moving.
2. Run:

```bash
bash ~/dev/jetunc-sonargraph/guide/scripts/fetch-headers.sh
```

Expected ending:

```
  found   packages/Event/xAOD/xAODJet/xAODJet/Jet.h
  found   packages/Control/AthToolSupport/AsgTools/AsgTools/AsgTool.h
  found   externals/include/TFile.h
  found   externals/include/eigen3/Eigen/Core
  found   externals/include/boost/version.hpp
DONE: headers are in …/dev/jetunc-sonargraph/deps
```

If it says the image is not on this Mac, it prints the download command. That download is several gigabytes, so run it on good Wi-Fi.

### Review A (15 min)

**Recall (5 min).** Answer aloud, then check.

1. What does ccspy record? *Each file's compiler options, chiefly `-I` header folders and `-D` macros.*
2. Why is Docker involved? *The ATLAS headers come from an image; there is no normal Mac installer.*
3. What does `chmod +x` do? *Allows a file to run as a program.*

**Prove it (5 min).** Quit Terminal, reopen it, and run the Step 5 test from memory.

**Log it (5 min).** Create your findings log, then write your ccspy test result in it:

```bash
touch ~/dev/jetunc-sonargraph/findings.md && open -e ~/dev/jetunc-sonargraph/findings.md
```

**Ready to continue if:** Step 6 ended with `DONE`.

---

## Setup B: capture the compiler options (30 + 15 min)

**Goal:** 31 capture files, one per library source file.

### Step 1. Try ccspy on one file (5 min)

```bash
cd ~/dev/jetunc-sonargraph && mkdir -p try
```
```bash
echo 'int main() { return 0; }' > try/hello.cpp
```
```bash
bin/ccspy -ccspyTargetDir=try/out /usr/bin/clang++ -DTEST=1 -fsyntax-only try/hello.cpp
```
```bash
cat try/out/*.txt
```

Example result: the current folder, then the source file's full path, then one option per line, such as `-DTEST=1`. That is all a capture file is.

The pattern is always `ccspy`, then where to save, then the ordinary compiler command. ccspy's documentation calls this *prefix mode*.

### Step 2. Capture the library (10 min)

```bash
bash ~/dev/jetunc-sonargraph/guide/scripts/capture.sh
```

You will see one line per file, then a summary:

```
Source files:   31
Captured:       31   (must equal the line above)
Compiled clean: 31   (details of any errors: …/capture.log)
```

- **`Captured` must be 31.** This is the number that matters.
- **`Compiled clean` may be lower.** The headers were made for Linux, and your Mac's compiler may reject some. ccspy still records the options.

### Step 3. Check one real capture (5 min)

```bash
grep -l "Root/Helpers.cxx" ~/dev/jetunc-sonargraph/ccspy/*.txt | xargs head -8
```

Example: line 2 ends in `Root/Helpers.cxx`, followed by options such as `-DXAOD_STANDALONE`.

### Step 4. If some files had errors (10 min)

```bash
grep "error:" ~/dev/jetunc-sonargraph/capture.log | sort | uniq -c | sort -rn | head
```

| Message | Meaning | Action |
|---|---|---|
| `file not found` naming an ATLAS header | Header copy incomplete | Repeat Setup A, step 6 |
| `invalid value 'c++23'` | Old Apple compiler | Update through System Settings → General → Software Update |
| `STOP: …` | The script tells you which step was missed | Do that step |
| Other errors inside `deps/` | Linux header disliked by the Mac compiler | Continue. Judge it in Session 1 using Sonargraph's own log |

### Review B (15 min)

**Recall (5 min).**

1. Which number must be 31? *Captured.*
2. Were any source files changed? *No. The compiler only checked them.*
3. When must you repeat the capture? *After adding or removing a `.cxx` file, or changing header folders or macros.*

**Prove it (5 min).** Open any capture file and point out the source path, one `-D` and one `-I`.

**Log it (5 min).** Write the three summary numbers in `findings.md`.

**Ready to continue if:** Captured is 31.

## What not to do

- **Skip `CC=ccspy` in a makefile.** It suits projects that build normally on your Mac. This one does not.
- **Skip `go install`.** The copy in the app is enough.
- **Do not capture inside Docker.** The recorded paths would point to folders that do not exist on your Mac.
- **Skip `util/` and `testingMacros/`.** They add noise before you know the tool.

## Your folder now

```
~/dev/
├── JetUncertainties/          source code (unchanged)
└── jetunc-sonargraph/         your work folder
    ├── guide/                 this guide and scripts
    ├── bin/ccspy
    ├── deps/                  copied headers
    ├── ccspy/                 31 capture files
    ├── capture.log
    └── findings.md
```

Source: [ccspy README](https://github.com/sonargraph/ccspy).
