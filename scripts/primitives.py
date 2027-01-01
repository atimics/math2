#!/usr/bin/env python3
"""Inspect math2's audited primitive index; never assert or prove premises."""
import argparse
import copy
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "catalog" / "primitives.json"
EVIDENCE = {"kernel-general", "kernel-conditional", "kernel-end-to-end"}
FIELDS = {
    "id", "operation", "theme", "module", "import", "symbol", "evidence",
    "source_families", "upstream_assumptions", "rebuilt_families", "depends_on",
    "inputs", "output", "limits",
}
STRINGS = {"id", "operation", "theme", "module", "import", "symbol", "evidence", "output", "limits"}
LISTS = FIELDS - STRINGS
NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z][A-Za-z0-9_]*)+$")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def plan(rows, target):
    """Topologically order the selected composition, not the Lean import graph."""
    visiting, done, ordered = set(), set(), []

    def visit(key):
        require(key in rows, f"Unknown primitive: {key}")
        require(key not in visiting, f"Dependency cycle at {key}")
        if key in done:
            return
        visiting.add(key)
        for dep in rows[key]["depends_on"]:
            visit(dep)
        visiting.remove(key)
        done.add(key)
        ordered.append(rows[key])

    visit(target)
    obligations = sorted({p for row in ordered for p in row["upstream_assumptions"]})
    return {"target": target, "steps": ordered, "unproved_upstream_assumptions": obligations}


def validate(doc, root=ROOT):
    require(doc.get("schema_version") == 1, "Unknown schema version")
    snapshot = doc.get("upstream_snapshot", "")
    require(re.fullmatch(r"[0-9a-f]{40}", snapshot), "Snapshot must be an exact commit")
    workflow = (root / ".github/workflows/lean.yml").read_text(encoding="utf-8")
    require(f"UPSTREAM_SHA: {snapshot}" in workflow, "Index and audited upstream pins differ")
    audit_files = {
        name: (root / name).read_text(encoding="utf-8").splitlines()
        for name in ("scripts/Axioms.lean", "scripts/AxiomsEndToEnd.lean")
    }
    require(isinstance(doc.get("primitives"), list) and doc["primitives"], "Empty primitive index")
    rows, symbols = {}, set()
    for row in doc["primitives"]:
        require(isinstance(row, dict) and set(row) == FIELDS, "Invalid primitive fields")
        require(all(isinstance(row[key], str) and row[key].strip()
                    for key in STRINGS), "Empty required string")
        key = row["id"]
        require(NAME.fullmatch(key), f"Invalid primitive ID: {key}")
        require(key not in rows, f"Duplicate primitive: {key}")
        for field in LISTS:
            v = row[field]
            require(isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v),
                    f"{key}: invalid {field}")
            require(len(v) == len(set(v)), f"{key}: duplicate {field}")
        for field in ("source_families", "rebuilt_families"):
            require(all(re.fullmatch(r"\d{3}", x) for x in row[field]), f"{key}: invalid family")
        require(bool(row["inputs"]), f"{key}: declare input requirements")
        evidence = row["evidence"]
        require(evidence in EVIDENCE, f"{key}: unknown evidence {evidence}")
        require(bool(row["upstream_assumptions"]) == (evidence == "kernel-conditional"),
                f"{key}: conditional premise/evidence mismatch")
        require(bool(row["rebuilt_families"]) == (evidence == "kernel-end-to-end"),
                f"{key}: rebuilt families/evidence mismatch")
        require(set(row["rebuilt_families"]) <= set(row["source_families"]),
                f"{key}: rebuilt families must be source families")
        symbol = row["symbol"]
        require(NAME.fullmatch(symbol) and symbol not in symbols, f"{key}: invalid or duplicate symbol")
        symbols.add(symbol)
        for field in ("module", "import"):
            module = row[field]
            require(all(re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", part)
                        for part in module.split(".")), f"{key}: invalid module path")
            module_file = root / (module.replace(".", "/") + ".lean")
            require(module_file.is_file(), f"{key}: import or module missing: {module}")
        source = (root / (row["module"].replace(".", "/") + ".lean")).read_text(encoding="utf-8")
        basename = symbol.rsplit(".", 1)[1]
        require(re.search(r"(?m)^\s*(?:theorem|lemma)\s+" + re.escape(basename) + r"\b", source),
                f"{key}: declared theorem not found in named module")
        audits = audit_files["scripts/AxiomsEndToEnd.lean" if evidence == "kernel-end-to-end"
                            else "scripts/Axioms.lean"]
        for command in ("#assert_standard_axioms", "#print axioms"):
            require(f"{command} {symbol}" in audits, f"{key}: missing {command} {symbol}")
        rows[key] = row

    for key, row in rows.items():
        result = plan(rows, key)
        require(set(result["unproved_upstream_assumptions"]) <= set(row["upstream_assumptions"]),
                f"{key}: an upstream obligation would disappear in composition")
        requires = {f for step in result["steps"] for f in step["source_families"]}
        require(requires <= set(row["source_families"]), f"{key}: source-family provenance dropped")
    return rows


def self_test(doc, rows):
    # Test the actual planner's cycle/unknown-reference checks, independently of the index.
    malformed = copy.deepcopy(rows)
    key = next(iter(malformed))
    malformed[key]["depends_on"] = [key]
    try:
        plan(malformed, key)
    except ValueError as error:
        require("cycle" in str(error), "Expected cycle rejection")
    else:
        raise ValueError("Cycle was accidentally accepted")
    malformed[key]["depends_on"] = ["nonexistent.primitive"]
    try:
        plan(malformed, key)
    except ValueError as error:
        require("Unknown primitive" in str(error), "Expected missing dependency rejection")
    else:
        raise ValueError("Missing dependency was accepted")
    # A dependency with an unproved upstream assumption may not be relabelled general.
    malformed_doc = copy.deepcopy(doc)
    mapping = {r["id"]: r for r in malformed_doc["primitives"]}
    mapping["approximation.pi_mobius"]["evidence"] = "kernel-general"
    mapping["approximation.pi_mobius"]["upstream_assumptions"] = []
    try:
        validate(malformed_doc)
    except ValueError as error:
        require("obligation" in str(error), "Expected dropped premise rejection")
    else:
        raise ValueError("Dropped upstream obligation was accepted")
    expected = ["approximation.pi", "approximation.mobius", "approximation.pi_mobius"]
    route = plan(rows, "approximation.pi_mobius")
    require([r["id"] for r in route["steps"]] == expected, "Unexpected approximation route")
    require(route["unproved_upstream_assumptions"] == ["OAIHyp.PiExponentMain"],
            "Unexpected approximation obligations")
    route = plan(rows, "algebra.extension_projection")
    require(route["unproved_upstream_assumptions"] == ["OAIHyp.KaplanskyMainClaim"],
            "Unexpected algebra obligations")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="Validate selected metadata, declarations and audit coverage")
    sub.add_parser("list", help="List every selected primitive")
    for action in ("show", "plan"):
        sub.add_parser(action).add_argument("id")
    args = parser.parse_args()
    try:
        doc = json.loads(INDEX.read_text(encoding="utf-8"))
        rows = validate(doc)
        if args.command == "check":
            self_test(doc, rows)
            print(f"{len(rows)} selected primitives; provenance and plans validated.")
            return
        if args.command == "list":
            result = doc
        elif args.command == "show":
            require(args.id in rows, f"Unknown primitive: {args.id}")
            result = rows[args.id]
        else:
            result = plan(rows, args.id)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f"math2 index: {error}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
