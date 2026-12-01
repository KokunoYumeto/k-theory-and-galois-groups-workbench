#!/usr/bin/env python3
"""Rerun four supplied mathematical certificates without editing their sources.

This is a newly written orchestration harness.  It does not reimplement the
mathematics in the supplied certificates.  Source files and their local imports
are read from the attached-source tree and copied into a temporary directory;
only this harness and its receipts belong in the returned work archive.

Example:
  python VOL_I_B_SECTIONS_rerun_charp_certificates.py \
    --source-root /absolute/path/to/VOL_I_B_SECTIONS_source \
    --receipt /absolute/path/to/current_rerun_receipt.json

The receipt retains exact commands, hashes of every copied input, exit status,
captured output, and hashes of the unannotated generated JSON payloads.  It does
not overwrite retained audit outputs or imply an independent reimplementation.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile


CASES = (
    {
        "statement_id": "LOCAL:INTAKE_A:A1-G04-ordinary5",
        "certificate": "quintic_family",
        "source_dir": "returns/INTAKE_A/INTAKE_A/code",
        "entry": "a1_step4_quintic_family.py",
        "inputs": (
            "a1_step4_quintic_family.py",
            "a1_step4_quintic_theta.py",
            "a1_binary_jacobian.py",
            "a1_small_fields.py",
        ),
        "outputs": (
            "audit/a1_step4_quintic_family.json",
            "audit/a1_step4_quintic_theta_elimination.json",
        ),
    },
    {
        "statement_id": "LOCAL:INTAKE_A:A1-G04-ordinary5",
        "certificate": "quintic_theta_elimination",
        "source_dir": "returns/INTAKE_A/INTAKE_A/code",
        "entry": "a1_step4_quintic_theta.py",
        "inputs": (
            "a1_step4_quintic_theta.py",
            "a1_binary_jacobian.py",
            "a1_small_fields.py",
        ),
        "outputs": ("audit/a1_step4_quintic_theta_elimination.json",),
    },
    {
        "statement_id": "E:ANABELIAN_A1_SUCCESSOR:B.141",
        "certificate": "canonical_point_example",
        "source_dir": "returns/ANABELIAN_A1_SUCCESSOR/finite_checks/code",
        "entry": "b141_canonical_example.py",
        "inputs": ("b141_canonical_example.py",),
        "outputs": ("code/b141_canonical_example.json",),
    },
    {
        "statement_id": "E:ANABELIAN_A1_SUCCESSOR:B.145",
        "certificate": "quartic_automorphism_example",
        "source_dir": "returns/ANABELIAN_A1_SUCCESSOR/finite_checks/code",
        "entry": "b145_quartic_example.py",
        "inputs": ("b145_quartic_example.py",),
        "outputs": ("code/b145_quartic_example.json",),
    },
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    here = Path(__file__).resolve()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-root", type=Path,
        default=here.parents[2] / "VOL_I_B_SECTIONS_source",
    )
    parser.add_argument(
        "--receipt", type=Path,
        default=here.parents[1] / "audits" /
        "VOL_I_B_SECTIONS_charp_rerun_manifest.json",
    )
    args = parser.parse_args()
    source_root = args.source_root.resolve()
    receipt = {
        "kind": "current execution of supplied certificate programs",
        "independent_mathematical_reimplementation": False,
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "harness_sha256": sha256(here.read_bytes()),
        "invocation": [sys.executable, str(here), *sys.argv[1:]],
        "python": platform.python_version(),
        "source_root": str(source_root),
        "cases": [],
    }
    all_passed = True
    for case in CASES:
        entry = {
            "statement_id": case["statement_id"],
            "certificate": case["certificate"],
            "input_files": [],
            "outputs": [],
        }
        with tempfile.TemporaryDirectory(prefix="vol_i_b_charp_rerun_") as raw:
            temporary = Path(raw)
            (temporary / "code").mkdir()
            (temporary / "audit").mkdir()
            for name in case["inputs"]:
                source = source_root / case["source_dir"] / name
                data = source.read_bytes()
                destination = temporary / "code" / name
                destination.write_bytes(data)
                entry["input_files"].append({
                    "source": str(source),
                    "relative_source": str(Path(case["source_dir"]) / name),
                    "sha256": sha256(data),
                    "bytes": len(data),
                })
            command = [sys.executable, str(temporary / "code" / case["entry"])]
            entry["command"] = command
            entry["working_directory"] = str(temporary)
            completed = subprocess.run(
                command, cwd=temporary, text=True, capture_output=True, timeout=120,
            )
            entry.update(
                returncode=completed.returncode,
                stdout=completed.stdout,
                stderr=completed.stderr,
            )
            for relative in case["outputs"]:
                output = temporary / relative
                if not output.is_file():
                    entry["outputs"].append({"path": relative, "missing": True})
                    all_passed = False
                    continue
                data = output.read_bytes()
                payload = json.loads(data)
                entry["outputs"].append({
                    "path": relative,
                    "unannotated_bytes_sha256": sha256(data),
                    "bytes": len(data),
                    "top_level_keys": sorted(payload) if isinstance(payload, dict) else None,
                })
            entry["passed"] = completed.returncode == 0 and all(
                not result.get("missing", False) for result in entry["outputs"]
            )
            all_passed = all_passed and entry["passed"]
        receipt["cases"].append(entry)
        print(case["certificate"], "PASS" if entry["passed"] else "FAIL", flush=True)
    receipt["completed_utc"] = datetime.now(timezone.utc).isoformat()
    receipt["passed"] = all_passed
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps(receipt, indent=2) + "\n")
    print("Receipt:", args.receipt.resolve())
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
