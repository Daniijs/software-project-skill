"""Validate the story cards and generate backlog.md, backlog.csv and traceability.md."""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
STORIES = ROOT / "docs" / "requirements" / "stories"
WONT = "Won't"
RANK = {"Must": 0, "Should": 1, "Could": 2, "Won't": 3}

cards, errors = [], []
for path in sorted(STORIES.glob("E*.md")):
    text = path.read_text(encoding="utf-8")
    epic_id, epic_name = re.match(r"# (E\d+) — (.+)", text).groups()
    blocks = re.split(r"^## ", text, flags=re.M)[1:]
    for block in blocks:
        head = re.match(r"(US-(\d+)) — (.+)", block)
        sid, num, title = head.group(1), int(head.group(2)), head.group(3).strip()
        row = re.search(r"^\| (Must|Should|Could|Won't)[^|]*\| (\d+) SP[^|]*\| ([^|]*)\| ([^|]*)\|", block, re.M)
        if not row:
            errors.append(f"{sid}: card table not parsed")
            continue
        prio, sp, deps, phase = row.group(1), int(row.group(2)), row.group(3).strip(), row.group(4).strip()
        story = re.search(r"\*\*(As an?)\*\* (.+)", block)
        acs = re.findall(r"Scenario: (AC-(\d+)-(\d+)) ", block)
        if not story:
            errors.append(f"{sid}: story sentence missing")
        if len(acs) < 3:
            errors.append(f"{sid}: only {len(acs)} acceptance criteria")
        for ac, s, n in acs:
            if int(s) != num:
                errors.append(f"{sid}: {ac} does not match story number")
        if [int(n) for _, _, n in acs] != list(range(1, len(acs) + 1)):
            errors.append(f"{sid}: criteria not numbered consecutively")
        provisional = "provisional" in block.split("\n", 4)[3] if False else ("(provisional)" in row.group(0))
        cards.append(dict(id=sid, num=num, title=title, epic=epic_id, epic_name=epic_name,
                          file=path.name, prio=prio, sp=sp, phase=phase, provisional=provisional,
                          deps=re.findall(r"US-\d+", deps), acs=[a for a, _, _ in acs],
                          story=(story.group(1) + " " + story.group(2)) if story else ""))

ids = [c["id"] for c in cards]
if len(ids) != len(set(ids)):
    errors.append("duplicate story IDs")
expected = [f"US-{i:02d}" for i in range(1, len(ids) + 1)]
if sorted(ids, key=lambda x: int(x[3:])) != expected:
    errors.append("story IDs are not consecutive")
known = set(ids)
by_id = {c["id"]: c for c in cards}
for c in cards:
    for d in c["deps"]:
        if d not in known:
            errors.append(f"{c['id']}: unknown dependency {d}")
        elif d == c["id"]:
            errors.append(f"{c['id']}: depends on itself")

# Topological order: Must before Should before Could, then ID; a story never precedes a dependency.
order, done = [], set()
active = [c for c in cards if c["prio"] != "Won't"]
wont = [c for c in cards if c["prio"] == "Won't"]
for c in active:
    for d in c["deps"]:
        if d in by_id and by_id[d]["prio"] == "Won't":
            errors.append(f"{c['id']}: depends on a Won't story {d}")
pending = sorted(active, key=lambda c: (RANK[c["prio"]], c["num"]))
while pending:
    for c in pending:
        if all(d in done for d in c["deps"]):
            order.append(c); done.add(c["id"]); pending.remove(c); break
    else:
        errors.append("dependency cycle among: " + ", ".join(c["id"] for c in pending))
        break

# Requirements (Sprint 1): every row of the four catalogues cites the stories it comes from.
REQ_FILES = {"FR": "functional.md", "IR": "information.md", "BR": "business-rules.md", "NFR": "non-functional.md"}
reqs_by_story = {c["id"]: [] for c in cards}
req_count = {}
for prefix, fname in REQ_FILES.items():
    path = ROOT / "docs" / "requirements" / fname
    if not path.exists():
        continue
    req_ids = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(rf"\| ({prefix}-(\d+)) \|", line)
        if not m:
            continue
        rid = m.group(1)
        req_ids.append(int(m.group(2)))
        if "Withdrawn in" in line:
            # A withdrawn requirement keeps its ID, so IDs are never reused, but has no story.
            continue
        sources = re.findall(r"US-\d+", line)
        if not sources:
            errors.append(f"{rid}: no source story")
        for s in sources:
            if s not in by_id:
                errors.append(f"{rid}: unknown story {s}")
            elif by_id[s]["prio"] == WONT:
                errors.append(f"{rid}: cites Won't story {s}")
            elif rid not in reqs_by_story[s]:
                reqs_by_story[s].append(rid)
    if req_ids != list(range(1, len(req_ids) + 1)):
        errors.append(f"{fname}: {prefix} IDs are not consecutive")
    req_count[prefix] = len(req_ids)
if req_count.get("FR"):
    for c in active:
        if not any(r.startswith("FR-") for r in reqs_by_story[c["id"]]):
            errors.append(f"{c['id']}: no functional requirement")

# Design records (Sprint 1): every story cited by a design record or an ADR, either by ID
# or inside a range written "US-a to US-b". A range skips Won't stories; an explicit citation
# of a Won't or unknown story, or a range with an unknown or reversed endpoint, is an error.
DESIGN_DOCS = [("design/c4.md", "C4"), ("design/models.md", "Models"),
               ("design/conversation-prototype.md", "Prototype"), ("design/threat-model.md", "Threat model"),
               ("design/cursor-spike.md", "Spike D-02")]
DESIGN_DOCS += [(f"adr/{p.name}", p.name[:4].join(("ADR-", ""))) for p in sorted((ROOT / "docs" / "adr").glob("0*.md"))]
design_by_story = {c["id"]: [] for c in cards}
for rel, label in DESIGN_DOCS:
    path = ROOT / "docs" / rel
    if not path.exists():
        continue
    # Quoted lines (starting with ">") are example messages about other projects, not citations.
    text = "\n".join(l for l in path.read_text(encoding="utf-8").splitlines() if not l.lstrip().startswith(">"))
    cited = set()
    for a, b in re.findall(r"US-(\d+) to US-(\d+)", text):
        bad = [f"US-{e}" for e in (a, b) if f"US-{int(e):02d}" not in by_id]
        if bad or int(a) >= int(b):
            errors.append(f"{rel}: invalid story range US-{a} to US-{b}"
                          + (f" (unknown {', '.join(bad)})" if bad else ""))
            continue
        cited |= {f"US-{n:02d}" for n in range(int(a), int(b) + 1)
                  if f"US-{n:02d}" in by_id and by_id[f"US-{n:02d}"]["prio"] != WONT}
    for s in re.findall(r"US-\d+", re.sub(r"US-\d+ to US-\d+", "", text)):
        if s not in by_id:
            errors.append(f"{rel}: unknown story {s}")
        elif by_id[s]["prio"] == WONT:
            errors.append(f"{rel}: cites Won't story {s}")
        else:
            cited.add(s)
    for s in cited:
        design_by_story[s].append(f"[{label}]({rel})")
if any(design_by_story.values()):
    for c in active:
        if not design_by_story[c["id"]]:
            errors.append(f"{c['id']}: no design record")

if errors:
    print("ERRORS"); print("\n".join(errors)); sys.exit(1)

def anchor(c):
    return f"requirements/stories/{c['file']}#" + re.sub(r"[^a-z0-9 -]", "", f"{c['id']} — {c['title']}".lower()).replace(" ", "-")

total = sum(c["sp"] for c in active)
epics = []
for c in cards:
    if not epics or epics[-1][0] != c["epic"]:
        epics.append((c["epic"], c["epic_name"], c["file"], []))
    epics[-1][3].append(c)

lines = ["# Product backlog", "",
         "Generated from the story cards in [stories/](stories/) by `python tools/build_backlog.py .`. Do not edit by hand: edit the cards and regenerate.", "",
         f"**{len(active)} stories in scope · {sum(len(c['acs']) for c in active)} acceptance criteria · {total} story points** ({len(wont)} removed stories are listed under Won't)", "",
         "| Priority | Stories | Story points |", "| --- | --- | --- |"]
for p in ("Must", "Should", "Could"):
    sel = [c for c in cards if c["prio"] == p]
    lines.append(f"| {p} | {len(sel)} | {sum(c['sp'] for c in sel)} |")
lines += ["", "Estimates are the product owner's relative proposals (Fibonacci scale; reference story US-24 = 3 SP). "
          "No velocity is claimed.", "",
          "## Won't have in v2.0.0", "",
          "| Item | Reason | Reconsider when |", "| --- | --- | --- |",
          "| Creating tasks through tracker APIs (Planner, Jira, Trello) | Needs per-tool authentication and app registration; CSV and GitHub cover the need | Several users ask for one specific tracker |",
          "| Generating a complete high-fidelity prototype automatically | Depends on design-tool connectors that most hosts lack | Design-tool connectors are common in the supported hosts |",
          "| Translating the skill package itself into other languages | Generated artifacts already follow the user's language | Users report that English instructions reduce quality |"]
WONT_REASON = {"US-106": ("Removed in 2.0.0: the skill does not log assistant use", "Users ask to record assistant use")}
for c in wont:
    reason, again = WONT_REASON.get(c["id"], ("Removed by decision D-01 ([interview 01](interview-01.md))", "Decision D-01 is reopened"))
    lines.append(f"| [{c['id']}]({anchor(c).replace('requirements/', '')}) {c['title']} | {reason} | {again} |")
lines += ["", "## Overview by epic", ""]
for eid, name, fname, cs in epics:
    lines += [f"### [{eid} — {name}](stories/{fname}) · {sum(1 for c in cs if c['prio'] != WONT)} stories in scope · {sum(c['sp'] for c in cs if c['prio'] != WONT)} SP", "",
              "| ID | Story | Priority | SP | Depends on | Criteria |", "| --- | --- | --- | --- | --- | --- |"]
    for c in cs:
        link = anchor(c).replace("requirements/", "")
        p = c["prio"] + (" (prov.)" if c["provisional"] else "")
        lines.append(f"| [{c['id']}]({link}) | {c['title']} | {p} | {c['sp']} | {', '.join(c['deps']) or '—'} | {len(c['acs'])} |")
    lines.append("")
lines += ["## Ordered backlog", "",
          "Order rule: Must before Should before Could; within a priority, the order of the phases; a story never comes before a story it depends on.", "",
          "| # | ID | Story | Priority | SP |", "| --- | --- | --- | --- | --- |"]
for i, c in enumerate(order, 1):
    lines.append(f"| {i} | {c['id']} | {c['title']} | {c['prio']} | {c['sp']} |")
(ROOT / "docs" / "requirements" / "backlog.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

# Optional map from story ID to GitHub issue number, written when the issues are created.
ISSUES_URL = "https://github.com/Daniijs/software-project-skill/issues/"
issue_map = {}
map_file = ROOT / "docs" / "requirements" / "issue-map.csv"
if map_file.exists():
    with map_file.open(encoding="utf-8") as f:
        issue_map = {r["ID"]: r["Issue"] for r in csv.DictReader(f)}

# Verification state per story. Stories not listed get the reference of their phase and "Not yet verified".
TRIALS_URL = "https://github.com/Daniijs/software-project-skill/blob/9895a2f/evals/v2/README.md"
REFS = {p.name[:3]: p.name for p in (ROOT / "software-project" / "references").glob("f[0-9][0-9]-*.md")}
verification = {}
ver_file = ROOT / "docs" / "requirements" / "verification.csv"
if ver_file.exists():
    with ver_file.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["Story"] not in by_id or by_id[r["Story"]]["prio"] == WONT:
                errors.append(f"verification.csv: unknown or Won't story {r['Story']}")
            for el in r["Package element"].split("; "):
                if "/" in el and not (ROOT / el).exists():
                    errors.append(f"verification.csv: {r['Story']} cites missing file {el}")
            verification[r["Story"]] = r
if errors:
    print("ERRORS"); print("\n".join(errors)); sys.exit(1)

def verified(c):
    return c["id"] in verification and verification[c["id"]]["Result"].startswith("Passed")

def element(c):
    if c["id"] in verification:
        return verification[c["id"]]["Package element"].split("; ")
    m = re.fullmatch(r"F(\d+)", c["phase"])
    if m and f"f{int(m.group(1)):02d}" in REFS:
        return [f"software-project/references/{REFS[f'f{int(m.group(1)):02d}']}"]
    return ["software-project/SKILL.md"]

def link_element(el):
    if "/" not in el:
        return el
    rel = el[len("docs/"):] if el.startswith("docs/") else f"../{el}"
    return f"[{el.rsplit('/', 1)[-1]}]({rel})"

def tests(c):
    if c["id"] not in verification:
        return "none yet"
    items = []
    for item in verification[c["id"]]["Tests"].split("; "):
        if item.startswith("Host trials 2026-12-09"):
            item = f"[Host trials of 9 December](verification/host-trials-2026-12-09.md){item[len('Host trials 2026-12-09'):]}"
        elif item.startswith("Host trials"):
            item = f"[Host trials of 7–8 December]({TRIALS_URL}){item[len('Host trials'):]}"
        elif item.startswith("tests/"):
            item = f"[{item[len('tests/'):]}](../{item})"
        items.append(item)
    return ", ".join(items)

# Sprint of each epic added after Sprint 2; other epics were delivered in Sprint 2.
SPRINT_BY_EPIC = {"E17": "Sprint 3"}

def state(c):
    if verified(c):
        return "Done"
    if result(c).startswith("Not yet implemented"):
        return "To do"
    return "Implemented"

def result(c):
    return verification[c["id"]]["Result"] if c["id"] in verification else "Not yet verified"

with (ROOT / "docs" / "requirements" / "backlog.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["ID", "Issue", "Title", "Type", "Epic", "Priority", "Estimate (SP)", "Sprint", "State", "Depends on", "Story", "Acceptance criteria"])
    for c in order:
        issue = f"#{issue_map[c['id']]}" if c["id"] in issue_map else ""
        w.writerow([c["id"], issue, c["title"], "User story", f"{c['epic']} {c['epic_name']}", c["prio"], c["sp"],
                    SPRINT_BY_EPIC.get(c["epic"], "Sprint 2"), state(c), " ".join(c["deps"]), c["story"].replace("**", ""), "; ".join(c["acs"])])

t = ["# Traceability matrix", "",
     "One row per story. Generated from the story cards, the requirement catalogues, the design records and "
     "[verification.csv](requirements/verification.csv) by `python -I tools/build_backlog.py .`. "
     "A story not listed in verification.csv shows the reference of its phase and \"Not yet verified\": "
     "it is implemented in the package but no test or trial covers it yet. "
     "The host trials of 7–8 December tested the package of commit bf9e704 and the round 2 changes; "
     "the host trials of 9 December tested the package of release 2.1.0 (zip SHA-256 7d6aaa79 before the version line changed) in the eleven scenarios.", "",
     "| Story | Issue | Acceptance criteria | Requirements | Design / ADR | Package element | Tests | Result |",
     "| --- | --- | --- | --- | --- | --- | --- | --- |"]
ORDER = {"FR": 0, "IR": 1, "BR": 2, "NFR": 3}
for c in active:
    issue = f"[#{issue_map[c['id']]}]({ISSUES_URL}{issue_map[c['id']]})" if c["id"] in issue_map else "planned"
    reqs = sorted(reqs_by_story[c["id"]], key=lambda r: (ORDER[r.split("-")[0]], int(r.split("-")[1])))
    t.append(f"| [{c['id']}]({anchor(c)}) | {issue} | {', '.join(c['acs'])} | {', '.join(reqs) or 'planned'} | {', '.join(design_by_story[c['id']]) or 'planned'} | {', '.join(link_element(e) for e in element(c))} | {tests(c)} | {result(c)} |")
(ROOT / "docs" / "traceability.md").write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")

print(f"OK: {len(active)} stories in scope, {len(wont)} Won't, {sum(len(c['acs']) for c in active)} criteria, {total} SP, {len(epics)} epics")
for p in ("Must", "Should", "Could"):
    print(p, sum(1 for c in cards if c["prio"] == p), sum(c["sp"] for c in cards if c["prio"] == p))
if req_count:
    print("Requirements:", ", ".join(f"{k} {v}" for k, v in req_count.items()))
