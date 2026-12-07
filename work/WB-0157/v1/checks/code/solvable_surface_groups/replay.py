#!/usr/bin/env python3
"""Run the fresh suite once and replay it from an isolated input-only folder.

This verifies reproducibility of the newly authored program, not the absent
historical executable or its output. The actual temporary path and all process
metadata are retained in REPLAY.json; the temporary folder is removed afterward.
Only Python's standard library is needed.
"""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(path):
    return {"bytes": path.stat().st_size,
            "sha256": sha256(path.read_bytes()).hexdigest()}


def manifest(directory, names):
    return {name: digest(directory/name) for name in names}


def execute(directory, names, interpreter):
    command = [interpreter, "-I", "-B", names[0],
               "--input", names[1], "--output", "results.json"]
    started = now()
    completed = subprocess.run(command, cwd=directory,
                               capture_output=True, check=False)
    ended = now()
    output = directory/"results.json"
    return {"cwd": str(directory), "command_argv": command,
            "started_utc": started, "ended_utc": ended,
            "exit_status": completed.returncode,
            "stdout_utf8": completed.stdout.decode("utf-8"),
            "stderr_utf8": completed.stderr.decode("utf-8"),
            "stdout_sha256": sha256(completed.stdout).hexdigest(),
            "stderr_sha256": sha256(completed.stderr).hexdigest(),
            "output": digest(output) if output.is_file() else None}


def main():
    root = Path(__file__).resolve().parent
    names = ["surface_centralizer_checks_reconstructed.py", "input.json",
             "requirements.txt"]
    interpreter = str(Path(sys.executable).resolve())
    evidence = {"schema": "solvable-surface-replay-v1",
                "provenance": "Fresh definition-based program; no historical supplied-program replay.",
                "python_version": platform.python_version(),
                "python_implementation": platform.python_implementation(),
                "python_full_version": sys.version,
                "runner_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                "baseline_inputs": manifest(root, names)}
    baseline = execute(root, names, interpreter)
    evidence["baseline"] = baseline
    evidence["baseline_inputs_after"] = manifest(root, names)
    (root/"baseline.stdout.txt").write_text(baseline["stdout_utf8"])
    (root/"baseline.stderr.txt").write_text(baseline["stderr_utf8"])
    if baseline["exit_status"] != 0:
        evidence["status"] = "BASELINE_FAILED"
        (root/"REPLAY.json").write_text(json.dumps(evidence, indent=2, sort_keys=True)+"\n")
        raise SystemExit(baseline["exit_status"] or 1)
    assert not baseline["stderr_utf8"]
    assert evidence["baseline_inputs"] == evidence["baseline_inputs_after"]
    with tempfile.TemporaryDirectory(prefix="solvable-surface-replay-", dir="/tmp") as temp:
        fresh = Path(temp)
        assert not list(fresh.iterdir())
        for name in names:
            shutil.copy2(root/name, fresh/name)
        initial_names = sorted(p.name for p in fresh.iterdir())
        assert initial_names == sorted(names)
        evidence["isolated_initial_names"] = initial_names
        evidence["isolated_inputs_before"] = manifest(fresh, names)
        assert evidence["isolated_inputs_before"] == evidence["baseline_inputs"]
        evidence["isolated"] = execute(fresh, names, interpreter)
        evidence["isolated_final_names"] = sorted(p.name for p in fresh.iterdir())
        evidence["isolated_inputs_after"] = manifest(fresh, names)
        (root/"isolated.stdout.txt").write_text(evidence["isolated"]["stdout_utf8"])
        (root/"isolated.stderr.txt").write_text(evidence["isolated"]["stderr_utf8"])
        if evidence["isolated"]["exit_status"] != 0:
            evidence["status"] = "ISOLATED_REPLAY_FAILED"
            (root/"REPLAY.json").write_text(json.dumps(evidence, indent=2, sort_keys=True)+"\n")
            raise SystemExit(evidence["isolated"]["exit_status"] or 1)
        shutil.copy2(fresh/"results.json", root/"isolated_results.json")
        evidence["byte_identical_generated_results"] = ((fresh/"results.json").read_bytes()
                                                        == (root/"results.json").read_bytes())
        evidence["byte_identical_process_stdout"] = (evidence["isolated"]["stdout_utf8"]
                                                    == baseline["stdout_utf8"])
        assert evidence["isolated_inputs_before"] == evidence["isolated_inputs_after"]
        assert not evidence["isolated"]["stderr_utf8"]
        assert evidence["isolated_final_names"] == sorted(names+["results.json"])
        assert evidence["byte_identical_generated_results"]
        assert evidence["byte_identical_process_stdout"]
    evidence["isolated_directory_removed_after_capture"] = not os.path.exists(temp)
    assert evidence["isolated_directory_removed_after_capture"]
    evidence["status"] = "PASS"
    evidence["finished_utc"] = now()
    (root/"REPLAY.json").write_text(json.dumps(evidence, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"status": "PASS", "core_cases": 33,
                      "additional_orbit_illustrations": 2,
                      "results_sha256": digest(root/"results.json")["sha256"],
                      "replay_sha256": digest(root/"REPLAY.json")["sha256"],
                      "isolated_cwd": temp}, sort_keys=True))


if __name__ == "__main__":
    main()
