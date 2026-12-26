# 3. Sonargraph Architect: the 20% that matters

Eight sessions. Each has 30 minutes of practice and a 15-minute review. Finish [Setup A and B](02-setup-ccspy.md) first.

## The plan

| # | Session | Question it answers | Main views |
|---|---|---|---|
| 1 | Create the system | Can Sonargraph read my code? | Workspace, Parser Log |
| 2 | Find your way around | What is in here? | System, Navigation, Properties |
| 3 | Follow dependencies | What uses what, and why? | Exploration, Parser Dependencies |
| 4 | Cycles | What is tangled? | Cycle Groups, Cycle, Cycle Breakup |
| | **Checkpoint 1** | Can you explain the structure without notes? | |
| 5 | Metrics and duplicates | Where are the hotspots? | Metrics, Duplicate Blocks |
| 6 | Architecture rules | Does the code follow its design? | Architecture File, Architecture |
| 7 | Issues and simulated fixes | What should be fixed, and would it help? | Issues, Tasks, Refactorings |
| 8 | Baseline, gate, report | Is it getting better or worse? | System Diff, Quality Gate |
| | **Checkpoint 2** | Final exercise | |

**If you only have time for four sessions, do 1, 3, 4 and 6.**

### What to skip for now

| Skip | Why |
|---|---|
| Groovy scripts and plugins | The built-in checks are enough to start |
| Architecture templates, connection schemes, interfaces | Plain layers cover this codebase |
| 3D treemaps, UML diagrams | Attractive, but they rarely change a decision |
| Sonargraph-Build, Enterprise, IDE plugins | For teams and automatic builds |
| Most of the metrics | Session 5 uses five |

### How to use this guide

- **Expected** results marked *(prediction)* were worked out from the source code, not read from Sonargraph. Small differences are normal. A large one is worth investigating.
- To find a missing view, use the menu **Window → Show View**.
- **F1** opens help for the view you are in.
- "Right-click" on a MacBook Air means click with two fingers.
- Keep the findings log open: `open -e ~/dev/jetunc-sonargraph/findings.md`

---

## Session 1: Create the system

**Goal:** Sonargraph reads all 31 source files.

**Key idea.** A *system* is Sonargraph's project file. A *module* is a part of it that contains code. A *compiler definition* tells Sonargraph which compiler to imitate.

### Practice (30 min)

**1. Open Sonargraph.** Press **Cmd + Space**, type `Sonargraph`, press **Return**.
- Example: a window opens with a row of icons (the *toolbar*) and mostly empty panels (the *views*).

**2. Check the compiler definition.** Open the preferences (**Window → Preferences**, or the **Sonargraph** menu) and find the **C/C++** compiler definitions page.
- `CLang` should be marked as the active definition. It is the default on a Mac.
- If it is not, select it and *activate* it. Selecting alone is not enough.

**3. Start the wizard.** Choose **File → New → System → System based on ccspy capturing directory**. The wording may differ slightly; look for "ccspy".
- Example: a *wizard* opens. It is a set of pages you move through with **Next**.

**4. Fill in the first pages.**

| Field | Enter |
|---|---|
| Compiler definition | `CLang` |
| Name | `JetUncertainties` |
| Directory | your home folder → `dev/jetunc-sonargraph` |
| Quality model | keep the suggested C++ one, if offered |
| ccspy directory | your home folder → `dev/jetunc-sonargraph/ccspy` |

Tip: in a Mac folder window, press **Cmd + Shift + G** and type `~/dev/jetunc-sonargraph` to jump straight there.

**5. Mark the root directory.** The wizard lists the folders it found. Mark **one** folder as root: `dev/JetUncertainties`. Do not mark anything under `deps`.
- Example: marking `dev/JetUncertainties` puts `Root`, `src` and the headers into one module.
- If the wizard offers only subfolders, mark `Root`, `src/components` and the inner `JetUncertainties` folder.

**6. Name the module** `JetUncertainties` and click **Finish**.
- Example: the Navigation view on the left now lists `JetUncertainties`.

**7. Read the code.** Press **Refresh** in the toolbar, or press **F5** (on a MacBook Air, **Fn + F5**). The first run may take several minutes.
- Example: a progress message appears, then the System view fills with figures.

**8. Check the parser log.** Open **Window → Show View → C/C++ Parser Log**.

| What you see | What to do |
|---|---|
| Empty, or a few errors | Good. Continue |
| A header "cannot be opened" | That file was not analysed. Repeat Setup A step 6, Setup B step 2, then Refresh |
| Many errors in standard headers, or about C++23 features | Do step 9 |
| Errors only inside `deps/` | Usually harmless. At worst, a dependency is missing |

**9. Only if needed: raise the C++ version.** Sonargraph's built-in `CLang` definition uses C++20, but this code is built as C++23.
1. In the compiler definitions page, create a new definition based on `CLang`. Name it `CLang-23`.
2. In its C++ options, change `--c++20` to `--c++23`.
3. Activate `CLang-23` and refresh.

If this makes things worse, activate `CLang` again.

**10. Save** with **File → Save**.
- Example: Finder shows a new Sonargraph system folder inside `dev/jetunc-sonargraph`, next to `ccspy`.

### Review (15 min)

**Recall (5 min)**
1. What does the ccspy folder give Sonargraph? *Header folders and macros for each source file.*
2. Why mark only one root? *To keep ATLAS and ROOT code out of your results.*
3. Where do parsing problems appear? *C/C++ Parser Log.*

**Prove it (5 min).** Close Sonargraph, reopen it, and open the system using **File → Open Recently Used**.

**Log it (5 min).** Write the compiler definition used and the number of parser errors.

**Ready to continue if:** the Navigation view shows `Root` with its source files.

---

## Session 2: Find your way around

**Goal:** know the four areas of the screen and read the overall health figures.

**Key idea.** Selecting something in one area updates the others.

| Area | Views | Use |
|---|---|---|
| Top left | Navigation, Namespaces, Files, Workspace | Choose something |
| Top right | System, Exploration, Metrics, Issues | Study it |
| Bottom right | Parser Dependencies, Properties | See the detail |
| Bottom left | Analyzers | See what is still running |

### Practice (30 min)

**1. Read the System view (5 min).** It groups key figures into boxes such as *Structure* and *Complexity*. Click **+** on a box for more.
- Expected: about 9,800 lines of code in 61 internal files *(prediction)*. `JetUncertaintiesDict.h` is missing, because no captured file includes it.

**2. Browse the Navigation view (5 min).** This shows folders and files. Open `JetUncertainties` → `Root` and double-click `Helpers.cxx`. The source code opens.

**3. Read the Properties view (5 min).** Click `Helpers.cxx` once and look at Properties. Find the **architecture filter name**. You need it in Session 6.
- Example: something like `JetUncertainties/Root/Helpers.cxx`.

**4. Compare the Namespaces view (5 min).** This groups code by its logical name instead of by folder. Open the `jet` namespace.
- Example: `jet` contains `UncertaintyComponent`. `JetUncertaintiesTool` is outside it, because it is declared in no namespace.

**5. Search (5 min).** Choose **Edit → Search…** and type `CorrelationMatrix`. Select the class; Navigation jumps to it.

**6. Look at the externals (3 min).** Find the node beginning **External** in Navigation. Those are ROOT and ATLAS classes your code uses. Sonargraph does not judge them.
- Example: search inside it for `TH1`, ROOT's histogram class.

**7. Check analysis depth (2 min).** Open **System → Analyzer Execution Level** and choose **Full**. Lower levels hide some results.
- Example: System Diff, used in Session 8, only runs at **Full**.

### Review (15 min)

**Recall (5 min)**
1. Navigation or Namespaces: which follows folders? *Navigation.*
2. Where is the architecture filter name? *Properties view.*
3. What is an external? *Code you use but do not own.*

**Prove it (5 min).** In under two minutes, open the source of `UncertaintyGroup` using search only.

**Log it (5 min).** Copy three figures from the System view with their names.

**Ready to continue if:** you can get from a class name to its source code.

---

## Session 3: Follow dependencies

**Goal:** answer "why does A depend on B?" down to the line of code.

**Key idea.** A *dependency* means one piece of code needs another. In the Exploration view, code near the top uses code below it. Arcs on the **left** point down, which is healthy. Arcs on the **right** point up, which deserves a question.

### Practice (30 min)

**1. Open an Exploration view (5 min).** In the toolbar, open the Exploration drop-down and choose **Physical**. Click **+** to open the module, then `Root`.
- Example: the source files appear in a column, joined by curved lines called *arcs*.
- Lost? The **Home** button in the toolbar resets the view.

**2. Focus on one file (8 min).** Without a focus, the picture is too busy.
1. In Navigation, right-click `Root/UncertaintyGroup.cxx`.
2. Choose **Show In Exploration View → Out**.
- Expected: it uses `UncertaintyGroup.h` and `Helpers.h` or code reached through them *(prediction)*.

**3. Ask the opposite question (5 min).** Right-click `JetUncertainties/Helpers.h` and choose **Show In Exploration View → In**.
- Expected: most of the library appears. `Helpers` is included by 27 of the 30 other components *(measured from includes)*.
- Meaning: a change to `Helpers` can affect almost everything.

**4. Go down to the code (7 min).** Click one arc. Look at **Parser Dependencies (Out)** at the bottom right. Double-click a row.
- Example: from `CombinedMassUncertaintyComponent.cxx`, a row leads to the line that creates a `new UncertaintyGroup`.
- If the list does not change, click its **pin** button so it follows the current view.

**5. Try two other views (5 min).**
- Select three files in Navigation, right-click and open the **Graph view**. It draws boxes in levels. Best for a handful of items.
- Right-click one file and open the **Dependencies view**. It shows tables of incoming, internal and outgoing dependencies. Best for exact lists.

### Review (15 min)

**Recall (5 min)**
1. What does focus **In** show? *Everything that uses the selected item.*
2. Which side shows upward arcs? *The right.*
3. Which view shows the line of code? *Parser Dependencies.*

**Prove it (5 min).** Find the exact line where `JetUncertaintiesTool.cxx` creates a `CorrelationMatrix`. Check: lines 2159 and 2178.

**Log it (5 min).** Finish this sentence with evidence: "If I change `Helpers`, I must retest … because …"

**Ready to continue if:** you can explain one arc from picture to code.

---

## Session 4: Cycles

**Goal:** find the library's cycle, understand it, and find the cheapest way to break it.

**Key idea.** A *cycle* means A needs B and B needs A. You cannot understand, test or reuse either alone.

```
JetUncertaintiesTool  ──creates──▶  CorrelationMatrix
         ▲                                 │
         └──────── asks for values ────────┘
```

**A trap in C++.** New systems treat each header and each `.cxx` as separate items. Here that hides the cycle, because the `.cxx` files point only at headers. Turning on **component creation** joins `X.h` and `X.cxx` into one component called `X`.

### Practice (30 min)

**1. Look before changing anything (5 min).** Open **Window → Show View → Cycle Groups**.
- Expected: no component cycle *(prediction)*. You may see a cycle between classes, labelled *logical*.

**2. Turn on component creation (5 min).** Open **System → Configure…**, look for the C++ setting about creating components, and turn it on. Refresh.
- Example: in Navigation, `CorrelationMatrix.h` and `CorrelationMatrix.cxx` now belong to one component, `CorrelationMatrix`.

**3. Look again (3 min).**
- Expected: one component cycle group with two members, `JetUncertaintiesTool` and `CorrelationMatrix` *(prediction)*.
- Same code, different result. The setting changed what counts as one item.

**4. Open the Cycle view (7 min).** Right-click the cycle group and open it in the Cycle view. Click each arrow and read Parser Dependencies.
- Example: one direction shows the matrix being created. The other shows functions such as `initializeForPt(const JetUncertaintiesTool&)`.

**5. Compute a break-up (7 min).** Right-click the **empty background** of the Cycle view and open **Cycle Breakup**. Press **Compute**.
- The table lists dependencies to remove, in order.
- Compare the two directions. The one with fewer code references is usually cheaper to cut.

**6. Think like an architect (3 min).** Cheapest is not always best. Two options here:
- Move the two "get matrix" functions out of `JetUncertaintiesTool`. This removes the tool → matrix direction.
- Give `CorrelationMatrix` a small interface to ask for values, instead of the whole tool. This removes the other direction.

Keep component creation **on** for the remaining sessions.

### Review (15 min)

**Recall (5 min)**
1. Why is a cycle harmful? *Neither part stands alone.*
2. Why did the cycle first stay hidden? *Headers and source files counted separately.*
3. What does Compute suggest? *A set of dependencies to remove.*

**Prove it (5 min).** Draw the cycle on paper with one line of code as evidence for each arrow.

**Log it (5 min).** Record the cycle, your preferred cut, and one reason.

**Ready to continue if:** you can defend your choice of cut.

### Checkpoint 1

Without notes, explain aloud in two minutes: what the library does, what sits at the top and bottom, and where it is tangled. If you get stuck, repeat that session before moving on.

---

## Session 5: Metrics and duplicates

**Goal:** name the three worst hotspots and say why.

**Key idea.** Use five metrics and ignore the rest.

| Metric | Plain meaning | Worry when |
|---|---|---|
| Lines of Code | Size | A file is over 900 (default) |
| Modified Cyclomatic Complexity | Paths through a function | Over 15 (default) |
| Number of Statements | Length of a function | Over 100 (default) |
| NCCD | How interconnected everything is | Well above 1 |
| Relative Cyclicity | Share of the code in cycles | Above 0 |

### Practice (30 min)

**1. Find the biggest file (7 min).** Open the **Metrics** view. Choose the **Source File** level at the top left, then **Lines of Code**. Click the value column to sort.
- Expected: `JetUncertaintiesTool.cxx`, about 2,300 lines. It should be the only file above 900; the next has about 660.

**2. Find the most complex functions (8 min).** Change the level to **Routine** and choose **Modified Cyclomatic Complexity**.

| Function | Standard complexity, measured |
|---|---:|
| `JetUncertaintiesTool::initialize` | 99 |
| `JetUncertaintiesTool::buildUncertaintyComponent` | 76 |
| `FlavourUncertaintyComponent::initialize` | 55 |

The *modified* version counts a whole `switch` as 1, so Sonargraph's values can be lower. `buildUncertaintyComponent` should drop, because it chooses between many cases.

**3. Read the code behind a number (5 min).** Double-click `buildUncertaintyComponent`. Is it hard to understand, or just long and repetitive? Metrics point; you decide.
- Example verdict: "Long, because it handles 17 component types one after another. Each step is simple. Splitting it is worthwhile but not urgent."

**4. Check the system level (4 min).** Change the level to **System** or **Module** and find **NCCD**.
- Expected: roughly 2 with component creation on *(prediction from includes: 1.96)*.

**5. Look for duplicates (6 min).** Open the **Duplicate Blocks** view and double-click an entry to compare the copies side by side.
- Look for `CombinedMassUncertaintyComponent` with `PtAbsMassUncertaintyComponent`, where about 31 lines match.
- `PtMassEta…` and `PtAbsMassEta…` are near copies. Sonargraph tolerates small differences, so it may list them too.

### Review (15 min)

**Recall (5 min)**
1. What does complexity count? *Separate paths through a function.*
2. Why may Sonargraph's value be lower than 76? *It counts a switch once.*
3. Does a high number prove bad code? *No. It tells you where to look.*

**Prove it (5 min).** In four minutes, show the largest file, the most complex function and one duplicate.

**Log it (5 min).** List three hotspots, each with a number **and** your judgement after reading the code.

**Ready to continue if:** you can say which hotspot you would fix first.

---

## Session 6: Architecture rules

**Goal:** write the intended design as rules and let Sonargraph find violations.

**Key idea.** You name groups of code, called *artifacts*, and say which may use which. Anything else is a violation. A `relaxed` artifact may use every artifact defined **below** it, and none above.

```
EntryPoints → Tools → Correlation → Grouping → Components → Histograms → Foundation
```

### Practice (30 min)

**1. Start small (8 min).** In the **Files** view, right-click the **Architecture** folder and create a new architecture file named `first`. (**File → New → New Architecture File…** does the same.) Replace its contents with:

```
artifact Tools
{
    include "**/JetUncertaintiesTool*"
}

artifact Foundation
{
    include "**/Helpers*"
}
```

`*` matches part of a name. `**` matches any number of folders. Save with **Cmd + S**.

**2. Switch on the check (3 min).** Right-click `first` in Files and choose **Add to Architecture Check…**, unless it is already checked.
- Expected: violations from `Tools` to `Foundation`, because nothing allows that use.

**3. Allow it (3 min).** Add one line inside `Tools`, after the `include`:

```
    connect to Foundation
```

Save. The violations should disappear. You now know the core of the language.

**4. Load the full layering (6 min).**
1. Remove `first` from the check using the same right-click menu.
2. Create a second file named `layers`.
3. In Terminal, copy the prepared rules:

```bash
pbcopy < ~/dev/jetunc-sonargraph/guide/scripts/jetunc-layers.arc
```

4. Click in the `layers` editor, press **Cmd + A**, then **Cmd + V**, then **Cmd + S**.
5. Add `layers` to the check.

**5. Check that every file has a home (4 min).** Open **Window → Show View → Architecture View**. Look under *Unassigned internal components*.
- Expected: empty. If a pattern shows a warning, compare it with the architecture filter name in Properties.

**6. Read the violations (6 min).** Expected: two groups *(prediction)*.

| From | To | Verdict |
|---|---|---|
| `CorrelationMatrix` | `JetUncertaintiesTool` | The cycle from Session 4, seen as an upward dependency |
| `CombinedMassUncertaintyComponent` | `UncertaintyGroup` | A component that contains groups |

Each group may appear as many issues, one for each place in the code. Double-click one to see the line.

For each, decide: **is the code wrong, or is the rule wrong?** The second may be a sensible design. If you agree, move that class into `Grouping` by adding this line there:

```
    include "**/CombinedMassUncertaintyComponent*"
```

It works because `Grouping` comes first in the file, and the first match wins.

### Review (15 min)

**Recall (5 min)**
1. What is an artifact? *A named group of code.*
2. What may a `relaxed` artifact use? *Everything defined below it.*
3. When does a rule take effect? *When its file is added to the architecture check.*

**Prove it (5 min).** Swap `Histograms` and `Components` in the file and predict the result. Save, compare, then undo with **Cmd + Z** and save again.

**Log it (5 min).** Record both violations and whether you would change the code or the rule.

**Ready to continue if:** you can write a two-artifact file from memory.

---

## Session 7: Issues and simulated fixes

**Goal:** turn findings into decisions, and test a fix without touching the code.

**Key idea.** A *virtual model* is a safe copy for decisions. The **Parser** model shows the facts. The **Modifiable** model holds your decisions.

### Practice (30 min)

**1. Create a practice model (3 min).** At the right of the toolbar, find the virtual model controls. Click the green **+** and name the new model `what-if`. Make sure it is selected.
- Example: the drop-down list beside the **+** now shows `what-if` instead of `Modifiable`.

**2. See the issues in order (7 min).** Open the **Issues** view, then the **Ranking** view. Ranking sorts by importance and urgency.
- Use the filter option at the top right to show one category, such as cycle groups.
- A yellow background means a filter is on.

**3. Make three decisions (8 min).** Right-click an issue for each:

| Choice | Use when | Example here |
|---|---|---|
| **Ignore** | Accepted, with a reason | A length warning on a long but simple function |
| **Fix** | It should be changed | The `CorrelationMatrix` cycle |
| **TODO** | A task on any element | "Split `JetUncertaintiesTool::initialize`" |

Always write a comment. An ignored issue without a reason is a mystery later.

**4. Simulate breaking the cycle (8 min).**
1. Open the Cycle Breakup view as in Session 4 and press **Compute**.
2. Select the suggested rows, right-click and create a **Delete Refactoring**.
3. Open the Cycle Groups view.
- Expected: the component cycle is gone in this model. Your source files are unchanged.

**5. Compare the models (4 min).** Note NCCD and the cycle count, switch to **Parser** in the toolbar, and compare. Then switch back.
- Example: the cycle returns in **Parser**, because that model always shows the real code.

### Review (15 min)

**Recall (5 min)**
1. Which model shows the facts? *Parser.*
2. Does a delete refactoring change your files? *No. It simulates the change.*
3. What must every Ignore have? *A reason.*

**Prove it (5 min).** Open the **Tasks** and **Refactorings** views and explain each entry.

**Log it (5 min).** Record NCCD and cycle count before and after. Is the improvement worth the work?

**Ready to continue if:** you can show the cycle present in one model and absent in the other.

---

## Session 8: Baseline, quality gate and report

**Goal:** detect whether the code improves or decays, and share the result.

**Key idea.** A *baseline* is a saved report to compare against. A *quality gate* is a pass or fail test.

### Practice (30 min)

**1. Return to the facts (1 min).** Select the **Modifiable** model in the toolbar.

**2. Create a baseline (6 min).** Open **Window → Show View → System Diff**. Click **New Baseline**, choose a **System** baseline and describe it, for example `Start of course, commit bf6ab05`.
- Expected: no differences yet.

**3. Cause a visible change (6 min).** In the Issues view, ignore one issue with the comment `practice`. Look at System Diff again.
- Expected: the changed resolution is listed.
- Remove it: open the **Ignore** view, right-click the entry and delete it.

**4. Create a quality gate (8 min).**
1. Choose **File → New → New Quality Gate…** and name it `No new problems`.
2. Right-click the baseline conditions node and add an issue condition that allows no added issues.
3. Activate the gate if it is not already active.
- Expected: it passes, because nothing has become worse.
- This style suits existing code. You accept today's problems and refuse new ones.

**5. Create a report (5 min).** Choose **File → Export to HTML/XML Report…**, select HTML and save it in `~/dev/jetunc-sonargraph`. Open it in Safari.

**6. Save a snapshot (4 min).** Choose **File → Save Snapshot…**. A snapshot is a read-only copy of the whole analysis that a colleague can open.
- Example: save it as `JetUncertainties-baseline` beside the report. It can include the source files, so check that sharing them is allowed.

### Review (15 min)

**Recall (5 min)**
1. What does System Diff compare? *Now against the baseline.*
2. Why "no new problems" rather than "no problems"? *It is achievable on existing code.*
3. Report or snapshot for someone without Sonargraph? *HTML report.*

**Prove it (5 min).** Show the gate's status and the conditions behind it.

**Log it (5 min).** Record the baseline name, gate status and report location.

### Checkpoint 2: final exercise

On another day, open the system without notes. In 15 minutes, produce:

1. The number of parser errors
2. The cycle, with one line of code for each direction
3. The top hotspot, with a number and your judgement
4. The architecture violations, each marked "fix code" or "fix rule"
5. The quality gate status

If you can do this, you have the core of Sonargraph.

---

## Troubleshooting

| Problem | Try |
|---|---|
| A view is missing | **Window → Show View** |
| No results after a change | **Refresh** in the toolbar |
| Results look stale or odd | **Clear**, then **Refresh** |
| Some issues or metrics are missing | **System → Analyzer Execution Level → Full** |
| The issue list looks short | Check for a filter (yellow background) and which virtual model is selected |
| The Mac slows during refresh | In the C/C++ preferences, lower the parser daemons from 8 to 4 |
| An architecture pattern matches nothing | Compare it with the architecture filter name in Properties |

## Short glossary

| Term | Meaning |
|---|---|
| Header (`.h`) | Says what code offers |
| Source (`.cxx`) | Contains the working code |
| Component | A header and its source, treated as one |
| Namespace | A named group of code, such as `jet` |
| Artifact | A named group in architecture rules |
| Violation | A dependency the rules do not allow |

## Sources

The manual is also inside the app: **Help** menu, or press **F1**.

| Topic | Manual page |
|---|---|
| Compiler definitions | [4.7](https://eclipse.hello2morrow.com/doc/standalone/content/cpp_installation_compiler_definition.html) |
| Component creation | [5.3.3](https://eclipse.hello2morrow.com/doc/standalone/content/ch05s03s03.html) |
| C++ systems and ccspy | [6.3](https://eclipse.hello2morrow.com/doc/standalone/content/system_creation_cpp.html) |
| Cycles | [8.10](https://eclipse.hello2morrow.com/doc/standalone/content/analyzing_cycles.html) |
| Metrics | [8.15](https://eclipse.hello2morrow.com/doc/standalone/content/examining_metrics_results.html) |
| Issues and virtual models | [9](https://eclipse.hello2morrow.com/doc/standalone/content/handling_detected_issues.html) |
| Architecture rules | [11](https://eclipse.hello2morrow.com/doc/standalone/content/architecture_definition.html) |
| Quality gates | [15](https://eclipse.hello2morrow.com/doc/standalone/content/defining_qualitygates.html) |
