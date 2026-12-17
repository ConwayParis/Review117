"""Verify the pinned Erdős 117 source, its Lean build and its axiom reports."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "Erdos117Exact.lean"
VERSION = "4.35.0"
HASHES = {
    "review/Target117.lean": "5d60dd6b577022da11c6930e733e81fe131d76636fefeb6aad0d73c7830a63d2",
    "review/Audit117.lean": "6d72c448808283a01d21e9676e964e6c0b5f256318933c8211739c9680139c4c",
    "docs/conditional-axioms.txt": "eef901d41c56bdae8bdb02e163025bb3eff54813bd4a684aec67ec251dc5c5a8",
    "docs/reference-axioms.txt": "736ee7cf6f88a178cf7fd859f64a1902065505d6ea2194642c6154b9bf932b73",
    SOURCE: "3e45ca9f94d9677d3b808fb626ad6968ea56282b7be0df15fb4cb54458ece613",
    "lakefile.toml": "699f005406eddcbe1316558998785da8a30264f59174141123d0606372fdae88",
    "lake-manifest.json": "d759bdbda3f73d5377cf6e88680b64e01c1e7afc84c841863b81a474bce745a5",
    "lean-toolchain": "ca5f1f601d34c49079e38d7e7041eb0f2a9c227fbc1df0f404820069a052330c",
}
REFERENCE = "027207842fd167a32b205f59d1a2b3c3fad8286883e204f997fd0a68af7762d2"
READER = "Reader117.checked"
AUDIT_OK = "Reader117 checked the least universal bound with only the allowed axioms."
TARGET = "Erdos117.erdos_117.variants.profile_numeric_article"
ROUTE = "Numerical proof passed 32 required and 16 excluded dependency checks."
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def check_inputs():
    for path, digest in HASHES.items():
        data = (ROOT / path).read_bytes()
        require(hashlib.sha256(data).hexdigest() == digest,
                f"{path} differs from the pinned version. For an edited proof, "
                "use lake build +Erdos117Exact.")
    source = (ROOT / SOURCE).read_bytes()
    require(hashlib.sha256(source[:1483880]).hexdigest() == REFERENCE,
            "The source prefix has changed.")
    code = re.sub(r"/-.*?-/|--[^\n]*", "", source.decode("utf-8"), flags=re.S)
    require(not re.search(r"\b(sorry|sorryAx|admit|axiom|native_decide)\b", code),
            "Unexpected proof placeholder, axiom or native decision in the source.")
    names = re.findall(r"^#print axioms ([\w.]+)$", code, re.M)
    require(len(set(names)) == len(names) == 962 and names[-1] == TARGET,
            "The list of declarations to audit has changed.")
    previous = set(re.findall(r"^#print axioms ([\w.]+)$",
                              source[:1483880].decode("utf-8"), re.M))
    require(len(previous) == 890, "The reference declaration list has changed.")
    check_reports((ROOT / "docs/reference-axioms.txt").read_text(encoding="utf-8"),
                  previous, check_route=False)
    check_reports((ROOT / "docs/conditional-axioms.txt").read_text(encoding="utf-8"),
                  set(names) - previous)
    return set(names)


def check_reports(text, expected, check_route=True):
    require("sorryAx" not in text and not re.search(r"declaration uses ['\x60]sorry", text),
            "Lean reported an incomplete proof.")
    found = set()
    pattern = (r"['\x60]([\w.]+)['\x60] (?:depends on axioms:\s*\[([^\]]*)\]"
               r"|does not depend on any axioms)")
    for name, values in re.findall(pattern, text):
        extra = {v.strip() for v in values.split(",") if v.strip()} - ALLOWED
        require(not extra, f"Unexpected axioms for {name} — {sorted(extra)}")
        found.add(name)
    missing = expected - found
    require(not missing, "Missing axiom reports for " + ", ".join(sorted(missing)[:5]))
    if check_route:
        require(ROUTE in text, "Missing dependency check from section 7.")


def read_command(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()


def packages():
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    for pkg in manifest["packages"]:
        yield ROOT / manifest["packagesDir"] / pkg["name"], pkg["rev"]


def check_revisions():
    for path, rev in packages():
        require(path.is_dir(), f"Missing package {path.name}.")
        actual = read_command("git", "-C", str(path), "rev-parse", "HEAD")
        require(actual == rev, f"Unexpected Git revision for {path.name} — {actual}")
        changed = read_command("git", "--no-optional-locks", "-C", str(path), "status",
                               "--porcelain", "--untracked-files=no", "--ignore-submodules=none")
        require(not changed, f"Tracked files in {path.name} have local changes. "
                "Use a clean checkout before verifying the pinned proof.")


def run(args, log, proof=False, env=None):
    print("$", *args, flush=True)
    count = 0
    error = False
    with log.open("w", encoding="utf-8", buffering=1) as out, subprocess.Popen(
        args, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8", errors="replace"
    ) as child:
        for line in child.stdout:
            msg = None
            if proof:
                try:
                    msg = json.loads(line)
                except ValueError:
                    pass
            if not isinstance(msg, dict) or "data" not in msg:
                out.write(line)
                print(line, end="", flush=True)
                continue
            data = str(msg["data"])
            pos = msg.get("pos") or {}
            location = f"{SOURCE}:{pos.get('line', '')}:{pos.get('column', '')}"
            severity = msg.get("severity", "")
            print(location, severity, data, file=out)
            if severity == "error":
                error = True
                print(location, data, flush=True)
            if "depends on axioms:" in data or "does not depend on any axioms" in data:
                count += 1
                if count % 50 == 0 or TARGET in data:
                    print(f"Received {count} of 962 axiom reports.", flush=True)
            if TARGET in data or ROUTE in data:
                print(data, flush=True)
        status = child.wait()
    require(status == 0 and not error, f"Command failed. See {log}.")


def check_reader(logs):
    """Import the module just compiled, even if Lake has a different cached copy."""
    reader = ROOT / "review"
    paths = read_command("lake", "env", sys.executable, "-c",
                         "import os; print(os.environ['LEAN_PATH'])")
    env = os.environ.copy()
    env["LEAN_PATH"] = str(logs) + os.pathsep + paths
    args = ["lean", "-DautoImplicit=false", "-DrelaxedAutoImplicit=false",
            "-s65536", "-R", str(reader)]
    target = logs / "Target117.olean"
    run([*args, "-o", str(target), str(reader / "Target117.lean")],
        logs / "target.log", env=env)
    require(target.is_file() and target.stat().st_size, "Missing reader target module.")
    log = logs / "audit.log"
    run([*args, str(reader / "Audit117.lean")], log, env=env)
    report = log.read_text(encoding="utf-8")
    check_reports(report, {READER}, check_route=False)
    require(AUDIT_OK in report, "The independent reader check did not finish.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-only", action="store_true",
                        help="check the pinned inputs offline and skip compilation")
    args = parser.parse_args()
    names = check_inputs()
    print("The declaration names match 890 historical reference reports and 72 conditional reports. "
          f"{len(names)} declarations listed in the complete source.", flush=True)
    if args.source_only:
        print("Source check only. Lean has not run.")
        return

    os.environ.setdefault("LEAN_NUM_THREADS", "2")
    elan = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan")) / "bin"
    if elan.is_dir():
        os.environ["PATH"] = str(elan) + os.pathsep + os.environ.get("PATH", "")
    for path, _ in packages():
        lock = path / ".git" / "index.lock"
        require(not lock.exists(), f"Git lock present at {lock}. "
                "Wait for other Git or Lake operations to finish before retrying.")

    folder = ROOT / "verification"
    folder.mkdir(exist_ok=True)
    logs = Path(tempfile.mkdtemp(dir=folder, prefix="run-"))
    print(f"Logs in {logs}", flush=True)
    print("[1/5] Preparing the Lean toolchain.", flush=True)
    require(read_command("lean", "--short-version") == VERSION, f"Expected Lean {VERSION}.")
    print("[2/5] Fetching dependencies and the Mathlib cache.", flush=True)
    run(["lake", "exe", "cache", "get"], logs / "cache.log")
    check_revisions()
    print("[3/5] Building the imports, including CFSG. This can take hours.", flush=True)
    run(["lake", "build", "+Erdos117Exact:deps"], logs / "imports.log")
    print("[4/5] Compiling the proof and auditing its dependencies.", flush=True)
    log = logs / "proof.log"
    output = logs / "Erdos117Exact.olean"
    run(["lake", "env", "lean", "--json", "-DautoImplicit=false",
         "-DrelaxedAutoImplicit=false", "-s65536", "-o", str(output), SOURCE],
        log, proof=True)
    require(output.is_file() and output.stat().st_size > 0, "Missing Lean output module.")
    check_reports(log.read_text(encoding="utf-8"), names)
    print("[5/5] Checking the independent statement and its axioms.", flush=True)
    check_reader(logs)
    require(check_inputs() == names, "Inputs changed during compilation.")
    check_revisions()
    record = (f"Lean {VERSION} checked {TARGET}\nSHA-256 {HASHES[SOURCE]}\n"
              f"Manifest SHA-256 {HASHES['lake-manifest.json']}\n"
              f"Audited {len(names)} axiom reports.\n{ROUTE}\n"
              f"Reader target SHA-256 {HASHES['review/Target117.lean']}\n"
              f"Reader audit SHA-256 {HASHES['review/Audit117.lean']}\n"
              f"{AUDIT_OK}\n")
    (logs / "verified.txt").write_text(record, encoding="utf-8")
    print(record, end="")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("Interrupted. Rerun the command to reuse the Lake build cache.")
    except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Verification failed. {exc}")
