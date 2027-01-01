"""Record selected upstream checks. No code path promotes a mathematical claim."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

import check_axioms

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog/frontier.json"
STAGES = ("configuration", "comparator", "statement_and_axioms")


def packet(selection):
    doc = json.loads(CATALOG.read_text())
    doc.update(selected=selection, run=os.getenv("GITHUB_RUN_ID"), revision=os.getenv("GITHUB_SHA"),
               preparation="unrun")
    for family in doc["families"].values():
        for item in family["checks"].values():
            item.update(stages=dict.fromkeys(STAGES, "unrun"), observed_axioms=None,
                        permitted_axioms=sorted(check_axioms.ALLOWED))
    return doc


def save(doc, out):
    out.mkdir(exist_ok=True)
    (out / "packet.json").write_text(json.dumps(doc, indent=2) + "\n")


def configuration(key, item, upstream, out):
    path = Path("ComparatorChallenges") / (key + ".json")
    raw = (upstream / path).read_bytes()
    (out / path.name).write_bytes(raw)
    expected = {
        "challenge_module": "ComparatorChallenges." + key,
        "solution_module": item["solution_module"],
        "theorem_names": [item["declaration"]],
        "definition_names": [],
        "permitted_axioms": item["permitted_axioms"],
        "enable_nanoda": item["nanoda"],
    }
    config = json.loads(raw)
    config["permitted_axioms"] = sorted(config["permitted_axioms"])
    if config != expected:
        raise ValueError(f"Unexpected comparator settings in {path}")
    return str(path)


def record_axioms(item, report):
    problems = check_axioms.check(report, [item["declaration"]])
    matches = list(check_axioms.REPORT.finditer(report))
    if len(matches) == 1 and matches[0]["name"] == item["declaration"]:
        raw = matches[0]["axioms"] or ""
        item["observed_axioms"] = sorted(a.strip() for a in raw.split(",") if a.strip())
    if problems:
        raise ValueError("\n".join(problems))


def run_command(cwd, log, command):
    # A fresh transient unit keeps the comparator's Unix socket restriction in CI.
    # A GitHub-hosted runner need not have a user bus. Ask the system
    # manager to launch a restricted service as the unprivileged runner.
    if os.getuid() == 0:
        raise ValueError("Refusing to run Lean as root")
    launch = ["systemd-run", "--user"]
    if os.environ.get("GITHUB_ACTIONS") == "true":
        launch = ["sudo", "-n", "systemd-run", f"--uid={os.getuid()}", f"--gid={os.getgid()}"]
    wrapped = [*launch, "--wait", "--pipe", "--collect", "--property=NoNewPrivileges=true",
               "--property=RestrictAddressFamilies=~AF_UNIX", "--working-directory", str(cwd),
               "-E", "HOME=" + os.environ["HOME"], "-E", "PATH=" + os.environ["PATH"],
               "--", shutil.which(command[0]) or command[0], *command[1:]]
    with log.open("w") as stream:
        print("$", *wrapped, file=stream, flush=True)
        subprocess.run(wrapped, cwd=cwd, stdout=stream, stderr=subprocess.STDOUT, check=True)


def execute(key, item, upstream, out):
    stages = item["stages"]
    try:
        stage = STAGES[0]
        config = configuration(key, item, upstream, out)
        stages[stage] = "passed"
        stage = STAGES[1]
        # Comparator builds the challenge and solution itself, in that
        # order. Never pre-build the solution outside its sandbox.
        comparison = out / f"{key}.comparator.log"
        run_command(upstream, comparison, ["lake", "env", "comparator", config])
        if "Your solution is okay!" not in comparison.read_text().splitlines():
            raise ValueError("Missing completion marker from the pinned comparator")
        stages[stage] = "passed"

        stage = STAGES[2]
        probe = out / (key + ".lean")
        symbol = item["declaration"]
        probe.write_text(f"import {item['solution_module']}\n"
                         "set_option pp.fullNames true\nset_option pp.universes true\n"
                         f"#check @{symbol}\n#print axioms {symbol}\n")
        report = out / f"{key}.statement.log"
        run_command(upstream, report, ["lake", "env", "lean", str(probe.resolve())])
        output = report.read_text()
        if not any(line.startswith(symbol) for line in output.splitlines()):
            raise ValueError("Missing Lean statement for " + symbol)
        record_axioms(item, output)
        stages[stage] = "passed"
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        stages[stage] = "failed"
        item["error"] = str(exc)
        print(f"{key}: {stage} failed: {exc}")
        return False
    return True


def verify_inputs(doc, upstream, out):
    def read(*args):
        return subprocess.check_output(args, cwd=upstream, text=True).strip()

    if read("git", "rev-parse", "HEAD") != doc["upstream"] or read("git", "status", "--porcelain", "--untracked-files=no"):
        raise ValueError("Expected a clean checkout at the dossier pin")
    if (upstream / "lean-toolchain").read_text().strip() != doc["toolchain"]:
        raise ValueError("Toolchain mismatch")
    shutil.copyfile(upstream / "lake-manifest.json", out / "lake-manifest.json")
    doc["tools"] = {"lean": read("lean", "--version"), "lake": read("lake", "--version")}
    for tool in ["comparator", "landrun", "lean4export", "nanoda_bin"]:
        if tool == "nanoda_bin" and not any(check["nanoda"] for check in doc["families"][doc["selected"]]["checks"].values()):
            continue
        binary = shutil.which(tool)
        if not binary:
            raise ValueError(f"Missing {tool}")
        doc["tools"][tool] = {"sha256": hashlib.sha256(Path(binary).read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=["388", "389", "390", "391"])
    parser.add_argument("--output", type=Path, default=Path("packet"))
    parser.add_argument("--upstream", type=Path, help="Pinned openai/math lean directory. Omit to plan only.")
    args = parser.parse_args()
    doc = packet(args.family)
    save(doc, args.output)
    if not args.upstream:
        return
    try:
        verify_inputs(doc, args.upstream, args.output)
    except Exception as exc:
        doc.update(preparation="failed", error=str(exc))
        save(doc, args.output)
        raise
    doc["preparation"] = "passed"
    save(doc, args.output)
    success = True
    for key, item in doc["families"][args.family]["checks"].items():
        if not execute(key, item, args.upstream.resolve(), args.output):
            success = False
        save(doc, args.output)
    if not success:
        raise SystemExit("Incomplete checks. Inspect packet.json and the individual logs.")


if __name__ == "__main__":
    main()
