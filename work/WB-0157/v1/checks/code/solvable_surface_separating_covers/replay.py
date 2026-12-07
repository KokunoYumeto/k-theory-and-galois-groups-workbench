#!/usr/bin/env python3
"""Run the finite incidence checker, then replay it in a fresh input-only folder."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile


INPUTS = ("separating_cover_incidence.py", "input.json", "requirements.txt")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def inventory(directory):
    return {p.name: {"bytes": p.stat().st_size, "sha256": sha(p.read_bytes())}
            for p in sorted(directory.iterdir()) if p.is_file()}


def now():
    return datetime.now(timezone.utc).isoformat()


def run_checker(directory):
    before = inventory(directory)
    command = [sys.executable, "-I", "-B", "separating_cover_incidence.py",
               "--input", "input.json", "--output", "results.json"]
    started = now()
    process = subprocess.run(command, cwd=directory, capture_output=True, check=False)
    finished = now()
    after = inventory(directory)
    output = (directory / "results.json").read_bytes() if (directory / "results.json").exists() else None
    record = {
        "command_argv": command, "cwd": str(directory), "started_utc": started,
        "finished_utc": finished, "exit_status": process.returncode,
        "initial_inventory": before, "final_inventory": after,
        "input_hashes_unchanged": all(before.get(name) == after.get(name) for name in INPUTS),
        "stdout_sha256": sha(process.stdout), "stdout_bytes": len(process.stdout),
        "stderr_sha256": sha(process.stderr), "stderr_bytes": len(process.stderr),
        "output_sha256": None if output is None else sha(output),
        "output_bytes": None if output is None else len(output),
    }
    return record, process.stdout, process.stderr, output


def main():
    root = Path(__file__).resolve().parent
    baseline, baseline_stdout, baseline_stderr, baseline_output = run_checker(root)
    (root / "baseline.stdout").write_bytes(baseline_stdout)
    (root / "baseline.stderr").write_bytes(baseline_stderr)
    with tempfile.TemporaryDirectory(prefix="surface-separating-checker-", dir="/tmp") as temp:
        isolated_root = Path(temp)
        for name in INPUTS:
            shutil.copy2(root / name, isolated_root / name)
        isolated, isolated_stdout, isolated_stderr, isolated_output = run_checker(isolated_root)
        isolated_name = str(isolated_root)
        isolated_initial_exact = set(isolated["initial_inventory"]) == set(INPUTS)
        isolated_final_exact = set(isolated["final_inventory"]) == set(INPUTS) | {"results.json"}
        (root / "isolated.stdout").write_bytes(isolated_stdout)
        (root / "isolated.stderr").write_bytes(isolated_stderr)
        if isolated_output is not None:
            (root / "isolated_results.json").write_bytes(isolated_output)
    checks = {
        "both_exit_zero": baseline["exit_status"] == isolated["exit_status"] == 0,
        "both_stderr_empty": not baseline_stderr and not isolated_stderr,
        "input_hashes_unchanged": baseline["input_hashes_unchanged"] and isolated["input_hashes_unchanged"],
        "isolated_initial_inputs_only": isolated_initial_exact,
        "isolated_final_inputs_plus_output_only": isolated_final_exact,
        "mathematical_output_bytes_identical": baseline_output is not None and baseline_output == isolated_output,
        "stdout_bytes_identical": baseline_stdout == isolated_stdout,
        "isolated_directory_removed_after_capture": not Path(isolated_name).exists(),
    }
    record = {
        "schema": "separating-cover-replay-v1", "record_written_utc": now(),
        "model": "GPT-6 Astra Pro",
        "effort": "Inherited from coordinating session; exact effort setting not exposed by runtime.",
        "python_implementation": platform.python_implementation(),
        "python_version": platform.python_version(), "interpreter": sys.executable,
        "driver_sha256": sha(Path(__file__).read_bytes()),
        "baseline": baseline, "isolated": isolated, "checks": checks,
        "limits": ["Only the declared finite cases are checked.",
                   "This driver is separately rerun in a fresh directory; its outer execution is recorded by the audit coordinator or reviewer."]
    }
    raw = (json.dumps(record, indent=2, sort_keys=True) + "\n").encode()
    (root / "REPLAY.json").write_bytes(raw)
    if not all(checks.values()):
        raise AssertionError("Replay failed; retained REPLAY.json and process streams describe the failure")
    summary = json.loads(baseline_output)["summary"]
    print(json.dumps({"summary": summary, "mathematical_output_sha256": sha(baseline_output),
                      "replay_record_sha256": sha(raw), "isolated_cwd": isolated_name}, sort_keys=True))


if __name__ == "__main__":
    main()
