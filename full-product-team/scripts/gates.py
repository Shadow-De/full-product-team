#!/usr/bin/env python3
"""Create and check a project's gate record in <project>/docs/project/.

  gates.py init   <project> [--size solo|startup|scale] [--name NAME]
  gates.py status <project> [--gate N]     exit 1 if the gates up to N (or the current gate) are open

An item counts when ticked and backed:   - [x] Restore tested => restored to staging 3 Jan, 4 min
A skipped item needs a reason:           - [-] Store listing => web only
"""
import argparse, datetime, pathlib, re, sys

# (level, text). Level 1 = every size, 2 = startup and scale, 3 = scale only.
GATES = [
    ("Problem", "Product", [
        (1, "First customer group named precisely"), (1, "Evidence from real people, not opinion"),
        (1, "Current alternatives compared"), (1, "Price and rough unit cost estimated"),
        (1, "Riskiest assumption tested"), (2, "Positioning understood by five target customers"),
        (3, "Business case approved by sponsor")]),
    ("Shape", "Product", [
        (1, "Success measure and guard number chosen"), (1, "First-version scope and not-doing list agreed by founder"),
        (1, "Main flow drawn with all states"), (1, "Target countries and legal duties listed"),
        (1, "First acquisition channel chosen"), (2, "Store, payment and domain accounts opened"),
        (2, "Tracking plan written"), (3, "Data protection impact assessment done")]),
    ("Foundation", "Tech lead", [
        (1, "Architecture and data model written"), (1, "Access rules listed per entity"),
        (1, "Design direction agreed"), (1, "Pipeline deploys and rolls back"),
        (1, "Secrets outside code, lockfile and release-age delay on"), (2, "Threat model with top five fixes"),
        (2, "Decision records for costly choices"), (3, "Architecture reviewed by an independent person")]),
    ("Build", "Tech lead", [
        (1, "Riskiest slice live first"), (1, "Every scoped slice works end to end"),
        (1, "Critical paths have automated tests"), (1, "Cross-user access test passes"),
        (1, "Main task tried by real users and fixes made"), (2, "Analytics events verified"),
        (2, "Error tracking and alerts on"), (3, "Load target met")]),
    ("Ready", "QA", [
        (1, "No open S1 or S2 bugs"), (1, "Tested on real phones and slow network"),
        (1, "WCAG 2.2 AA checked by keyboard and screen reader"), (1, "Speed targets met"),
        (1, "OWASP Top 10:2025 review clean of serious issues"), (1, "Backup restored for real"),
        (1, "Privacy notice and terms match the product"), (1, "Real payment and refund tested, if paid"),
        (2, "Incident roles and contact list written"), (2, "Store review passed, if a store app"),
        (3, "Independent penetration test closed")]),
    ("Launch", "Marketing", [
        (1, "Landing page live with true claims only"), (1, "Founder approved launch and spending"),
        (1, "Support contact answered by a person"), (1, "Funnel numbers visible"),
        (1, "First users watched through onboarding"), (2, "Email domain authenticated with working unsubscribe"),
        (2, "Sales script and objection answers ready"), (3, "Security and procurement pack ready")]),
    ("Grow", "Product", [
        (1, "Retention read for the first cohort"), (1, "Top three reasons for leaving or complaining known"),
        (1, "Cost to win and serve a customer known"), (1, "Keep, change or stop decided"),
        (2, "Next bet written with expected effect"), (3, "Quarterly security and access review done")]),
]
SIZES = {"solo": 1, "startup": 2, "scale": 3}
ITEM = re.compile(r"^\s*[-*]\s*\[([ xX-])\]\s*(.+?)\s*$")
HEAD = re.compile(r"^##\s*Gate\s+(\d+)[:.]?\s*(.*)$", re.I)


def init(root, size, name):
    d = root / "docs" / "project"
    d.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    lines = [f"# {name}: gates", "", f"Size: {size}. Started {today}.", "",
             "Tick with evidence: `- [x] Item => link, file or number`. Skip with a reason: `- [-] Item => why`.", ""]
    for i, (title, lead, items) in enumerate(GATES, 1):
        lines += [f"## Gate {i}: {title}", "", f"Lead: {lead}", ""]
        lines += [f"- [ ] {t}" for lvl, t in items if lvl <= SIZES[size]] + [""]
    files = {
        "gates.md": "\n".join(lines),
        "decisions.md": f"# {name}: decisions\n\nNewest first. Costly or outward-facing choices only.\n\n"
                        "| Date | Decision | Why | Options rejected | Decided by | Revisit when |\n|---|---|---|---|---|---|\n",
        "risks.md": f"# {name}: risks\n\n| Risk | Likelihood | Damage | Early sign | Action | Owner |\n|---|---|---|---|---|---|\n",
        "brief.md": f"# {name}: brief\n\n## First customer\n\n## Problem and evidence\n\n## Success measure\n\n"
                    "## In the first version\n\n## Not doing\n\n## Target countries\n\n## Open questions\n",
    }
    for f, text in files.items():
        p = d / f
        if p.exists():
            print(f"kept    {p}")
        else:
            p.write_text(text, encoding="utf-8")
            print(f"created {p}")
    return 0


def status(root, upto):
    p = root / "docs" / "project" / "gates.md"
    if not p.is_file():
        print(f"No gate record at {p}. Run init first.")
        return 2
    gates, cur = [], None
    for line in p.read_text(encoding="utf-8").splitlines():
        h = HEAD.match(line)
        if h:
            cur = {"n": int(h[1]), "title": h[2], "done": 0, "open": [], "bare": []}
            gates.append(cur)
            continue
        m = ITEM.match(line)
        if not m or cur is None:
            continue
        text, _, proof = (s.strip() for s in m[2].partition("=>"))
        if m[1] == " ":
            cur["open"].append(text)
        elif not proof:
            cur["bare"].append(text)
        else:
            cur["done"] += 1
    if not gates or not any(g["done"] or g["open"] or g["bare"] for g in gates):
        print("gates.md has no gates or items the script can read.")
        return 2
    current = None
    for g in gates:
        total = g["done"] + len(g["open"]) + len(g["bare"])
        passed = total > 0 and g["done"] == total
        if not passed and current is None:
            current = g
        print(f"{'PASSED' if passed else 'open  '}  Gate {g['n']} {g['title']:<11} {g['done']}/{total}")
    if upto is not None and upto not in [g["n"] for g in gates]:
        print(f"There is no gate {upto}.")
        return 2
    limit = upto if upto is not None else (current["n"] if current else 0)
    todo = [g for g in gates if g["n"] <= limit and (g["open"] or g["bare"] or not g["done"])]
    for g in todo:
        print(f"\nGate {g['n']} {g['title']} still needs:")
        for t in g["bare"]:
            print(f"  no evidence written: {t}")
        for t in g["open"]:
            print(f"  {t}")
    if not todo:
        print("\nAll clear." if current is None else f"\nGates up to {limit} are clear.")
    return 1 if todo else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("init"); a.add_argument("project"); a.add_argument("--size", choices=SIZES, default="solo"); a.add_argument("--name")
    b = sub.add_parser("status"); b.add_argument("project"); b.add_argument("--gate", type=int)
    o = ap.parse_args()
    root = pathlib.Path(o.project).resolve()
    if o.cmd == "init":
        return init(root, o.size, o.name or root.name)
    return status(root, o.gate)


if __name__ == "__main__":
    sys.exit(main())
