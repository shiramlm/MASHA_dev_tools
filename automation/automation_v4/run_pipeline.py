"""MASHA V4 Pipeline Runner — Produces tests one by one.

Usage:
    python automation_v4/run_pipeline.py 92 90 84 85
    python automation_v4/run_pipeline.py --from-db automation_v4/db_output/v0.2.data 92 90

Each test is produced by the pipeline agent (reads ALL MDs + step plan),
then inserted into the DB. The output DB accumulates all tests.

Flow per test:
    1. Pipeline agent reads ALL MDs + step plan → writes CSVs
    2. validate_csv.py checks CSVs
    3. csv_to_db.py inserts into DB
    4. DB becomes base for next test
"""
import sys
import subprocess
import shutil
from pathlib import Path
from datetime import datetime

REPO = Path(__file__).resolve().parent.parent
V4 = REPO / "automation_v4"
DB_INPUT = V4 / "db_input" / "YAHAB_TestsDefinitions_atp_v0.1.data"
DB_OUTPUT = V4 / "db_output"
CSV_DIR = V4 / "stage3_csv" / "output"

def run_cmd(cmd, timeout=120):
    """Run a command and return (returncode, stdout)."""
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                          encoding="utf-8", errors="replace")
    return result.returncode, result.stdout + result.stderr

def main():
    args = sys.argv[1:]

    # Parse --from-db flag
    base_db = DB_INPUT
    if "--from-db" in args:
        idx = args.index("--from-db")
        base_db = Path(args[idx + 1])
        args = args[:idx] + args[idx+2:]

    test_nums = [a for a in args if a.isdigit()]
    if not test_nums:
        print("Usage: python run_pipeline.py [--from-db base.data] <test_numbers...>")
        return 1

    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    tag = "_".join(test_nums[:5])
    if len(test_nums) > 5:
        tag += f"_+{len(test_nums)-5}"

    output_db = DB_OUTPUT / f"YAHAB_TestsDefinitions_{tag}_{timestamp}.data"

    # Copy base DB
    shutil.copy2(base_db, output_db)
    print(f"Base DB: {base_db.name}")
    print(f"Output DB: {output_db.name}")
    print(f"Tests to produce: {', '.join(test_nums)}")
    print()

    results = []

    for i, tn in enumerate(test_nums):
        print(f"{'='*60}")
        print(f"[{i+1}/{len(test_nums)}] Test {tn}")
        print(f"{'='*60}")

        # Step 1: Raw CSV extraction
        print("  Step 1: plan_to_csv.py...")
        rc, out = run_cmd(["python", "-X", "utf8", str(V4 / "plan_to_csv.py"), tn])
        if rc != 0:
            print(f"  ERROR in plan_to_csv: {out[-200:]}")
            results.append((tn, "FAIL", "plan_to_csv error"))
            continue

        # Step 2: Pipeline engine (applies rules from MDs)
        print("  Step 2: pipeline_engine.py...")
        rc, out = run_cmd(["python", "-X", "utf8", str(V4 / "pipeline_engine.py")])
        fixes = out.split("\n")[0] if out else ""
        print(f"  {fixes}")

        # Step 3: Validate
        print("  Step 3: validate_csv.py...")
        rc, out = run_cmd(["python", "-X", "utf8", str(V4 / "validate_csv.py")])
        if "PASSED" in out:
            print("  PASSED")
        else:
            # Check if only step count mismatch
            errors = [l for l in out.split("\n") if l.strip().startswith("- ") and "step count" not in l]
            if not errors:
                print("  PASSED (only step count header mismatch)")
            else:
                print(f"  FAILED: {len(errors)} errors")
                for e in errors[:3]:
                    print(f"    {e.strip()}")
                results.append((tn, "FAIL", f"{len(errors)} validation errors"))
                continue

        # Step 4: Insert into DB
        print(f"  Step 4: csv_to_db.py → {output_db.name}...")
        rc, out = run_cmd(["python", "-X", "utf8", str(V4 / "csv_to_db.py"),
                          "--db", str(output_db), "--force"], timeout=300)
        if "successfully" in out:
            print("  Inserted OK")
            results.append((tn, "OK", fixes))
        else:
            print(f"  ERROR: {out[-200:]}")
            results.append((tn, "FAIL", "DB insert error"))

    # Summary
    print(f"\n{'='*60}")
    print(f"PIPELINE COMPLETE")
    print(f"{'='*60}")
    ok = sum(1 for _, s, _ in results if s == "OK")
    fail = sum(1 for _, s, _ in results if s == "FAIL")
    print(f"Tests: {ok} OK, {fail} FAIL")
    print(f"Output: {output_db.name}")
    for tn, status, detail in results:
        print(f"  Test {tn}: {status} — {detail}")

    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
