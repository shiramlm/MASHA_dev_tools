"""
build_mapping.py - Function Mapping Builder for MASHA OTM Automation

Reads CHK.TXT (function catalog), C# wrapper source files, and TXT_OUTPUT files
to produce function_mapping.json and tolerance_mapping.json.

Usage:
    python build_mapping.py
"""

import json
import os
import re
from collections import defaultdict
from pathlib import Path

# --- Configuration ---
BASE_DIR = Path(__file__).resolve().parent.parent
CHK_FILE = BASE_DIR / "TXT_OUTPUT" / "parms & funcs" / "CHK.TXT"
TOL_FILE = BASE_DIR / "TXT_OUTPUT" / "parms & funcs" / "TOL.TXT"
WRAPPER_DIR = BASE_DIR / "MASHA_Wrapper"
TXT_OUTPUT_DIR = BASE_DIR / "TXT_OUTPUT"
OUTPUT_DIR = Path(__file__).resolve().parent

# Functions that are OTM-internal flow control (no DLL call needed)
OTM_FLOW_FUNCTIONS = {
    "test", "test_end", "remark", "label", "call", "return", "case",
    "set", "screen", "delay", "delay_sec", "select", "select_rd", "run",
    "ai_start", "beep", "dummy", "chng_tps", "set_attr", "open_test",
    "show_param", "mask_param", "report_prm", "new_report", "get",
    "get_read", "get_passwd", "set_dscrpt", "quit&run", "dec_failur",
    "push_param", "tst_loop", "op_linear", "ATP_SCR", "STD EQP ST",
    "VIDEO", "reserved", "spare-1", "spare-2",
}


def parse_chk_file(filepath):
    """Parse CHK.TXT to extract function definitions.

    Format:
        #    Command         Code   Params  Description
        1    case            407    4       description text
    """
    functions = {}
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            # Skip header lines
            if line.startswith("#") or line.startswith("-") or not line.strip():
                continue
            # Parse: index  name  code  params  description
            match = re.match(
                r"(\d+)\s+([\w&/\-\.\s]+?)\s+(\d+)\s+(\d+)\s*(.*)", line
            )
            if match:
                idx = int(match.group(1))
                name = match.group(2).strip()
                code = int(match.group(3))
                params = int(match.group(4))
                description = match.group(5).strip()
                functions[name] = {
                    "chk_index": idx,
                    "chk_code": code,
                    "chk_params": params,
                    "description": description,
                }
    return functions


def parse_csharp_files(wrapper_dir):
    """Parse all .cs files in MASHA_Wrapper to extract class and method signatures."""
    classes = {}

    for cs_file in sorted(wrapper_dir.glob("*.cs")):
        content = cs_file.read_text(encoding="utf-8")

        # Extract class name
        class_match = re.search(r"public\s+class\s+(\w+)", content)
        if not class_match:
            continue
        class_name = class_match.group(1)

        # Extract all public methods
        methods = {}
        method_pattern = re.compile(
            r"public\s+(?:void|bool|string|double|int)\s+(\w+)\s*\(([^)]*)\)",
            re.DOTALL,
        )
        for m in method_pattern.finditer(content):
            method_name = m.group(1)
            params_str = m.group(2).strip()

            # Parse parameters
            params = []
            if params_str:
                for p in params_str.split(","):
                    p = p.strip()
                    if not p:
                        continue
                    # Handle "out double result" or "string mode"
                    is_out = p.startswith("out ")
                    if is_out:
                        p = p[4:].strip()
                    parts = p.split()
                    if len(parts) >= 2:
                        param_type = parts[0]
                        param_name = parts[1]
                        params.append({
                            "name": param_name,
                            "type": param_type,
                            "is_out": is_out,
                        })

            methods[method_name] = {
                "class": class_name,
                "file": cs_file.name,
                "params": params,
                "input_params": [p for p in params if not p["is_out"]],
                "output_params": [p for p in params if p["is_out"]],
            }

        classes[class_name] = {
            "file": cs_file.name,
            "methods": methods,
        }

    return classes


def scan_txt_output_usage(txt_output_dir):
    """Scan all TXT_OUTPUT files to count function usage and collect parameter examples."""
    usage_counts = defaultdict(int)
    param_examples = defaultdict(lambda: defaultdict(set))

    for txt_file in sorted(txt_output_dir.glob("*.txt")):
        # Skip non-numeric filenames (like files in subdirs)
        if not txt_file.stem.isdigit():
            continue

        try:
            with open(txt_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.rstrip("\n")
                    if not line.strip():
                        continue

                    parts = line.split("|")
                    if not parts:
                        continue

                    func_name = parts[0].strip()
                    if not func_name:
                        continue

                    usage_counts[func_name] += 1

                    # Collect parameter examples (limit to 5 per position)
                    for i, param in enumerate(parts[1:6], start=1):
                        val = param.strip()
                        if val and val != "EMPTY" and len(param_examples[func_name][i]) < 5:
                            param_examples[func_name][i].add(val)
        except Exception as e:
            print(f"Warning: Error reading {txt_file}: {e}")

    # Convert sets to sorted lists for JSON serialization
    examples = {}
    for func, positions in param_examples.items():
        examples[func] = {
            str(k): sorted(v) for k, v in positions.items()
        }

    return dict(usage_counts), examples


def parse_tol_file(filepath):
    """Parse TOL.TXT to extract tolerance definitions.

    Format:
        #    Name         Lower        Upper        Units      Description
        1    OK           -99999999    999999999    INT        text
    """
    tolerances = {}
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("#") or line.startswith("-") or not line.strip():
                continue

            match = re.match(
                r"(\d+)\s+([\S]+(?:\s+[\S]+)*?)\s{2,}([\S]+)\s+([\S]+)\s+([\S]*)\s*(.*)",
                line,
            )
            if match:
                idx = int(match.group(1))
                name = match.group(2).strip()
                lower = match.group(3).strip()
                upper = match.group(4).strip()
                units = match.group(5).strip()
                description = match.group(6).strip()
                tolerances[name] = {
                    "index": idx,
                    "name": name,
                    "lower": lower,
                    "upper": upper,
                    "units": units,
                    "description": description,
                }
    return tolerances


def build_function_mapping(chk_functions, csharp_classes, usage_counts, param_examples):
    """Cross-reference all data sources to produce the complete function mapping."""

    # Build a flat lookup: method_name -> class info
    wrapper_methods = {}
    for class_name, class_info in csharp_classes.items():
        for method_name, method_info in class_info["methods"].items():
            wrapper_methods[method_name] = method_info

    functions = {}

    for func_name, chk_info in chk_functions.items():
        entry = {
            "chk_index": chk_info["chk_index"],
            "chk_code": chk_info["chk_code"],
            "chk_params": chk_info["chk_params"],
            "description": chk_info["description"],
            "usage_count": usage_counts.get(func_name, 0),
        }

        # Determine category
        if func_name in OTM_FLOW_FUNCTIONS:
            entry["category"] = "otm_flow"
            entry["class"] = None
            entry["method"] = None
            entry["otm_config"] = {
                "dll": None,
                "class": None,
                "function": func_name,
                "note": "OTM built-in flow control function",
            }
        elif func_name in wrapper_methods:
            method_info = wrapper_methods[func_name]
            entry["category"] = "wrapper"
            entry["class"] = method_info["class"]
            entry["method"] = func_name
            entry["file"] = method_info["file"]

            # Build parameter mapping
            input_params = []
            for i, p in enumerate(method_info["input_params"], start=1):
                param_entry = {
                    "index": i,
                    "name": p["name"],
                    "type": p["type"],
                }
                # Add examples from TXT files
                examples_key = str(i)
                if func_name in param_examples and examples_key in param_examples[func_name]:
                    param_entry["examples"] = param_examples[func_name][examples_key]
                input_params.append(param_entry)

            output_params = []
            for p in method_info["output_params"]:
                output_params.append({
                    "name": p["name"],
                    "type": p["type"],
                })

            entry["parameters"] = input_params
            entry["output_parameters"] = output_params

            entry["otm_config"] = {
                "dll": "MASHA_Wrapper.dll",
                "class": f"MASHA_Wrapper.{method_info['class']}",
                "function": func_name,
                "inputs": [f"Param{p['index']}->{p['name']}" for p in input_params],
                "outputs": [f"{p['name']} ({p['type']})" for p in output_params],
            }

            # Check for signature mismatches
            cs_input_count = len(method_info["input_params"])
            if cs_input_count != chk_info["chk_params"]:
                entry["signature_mismatch"] = {
                    "chk_params": chk_info["chk_params"],
                    "cs_input_params": cs_input_count,
                    "cs_total_params": len(method_info["params"]),
                    "note": (
                        f"CHK.TBL declares {chk_info['chk_params']} params, "
                        f"C# has {cs_input_count} input params. "
                        "TXT files use CHK.TBL count."
                    ),
                }
        else:
            # Hardware function not yet in wrapper
            entry["category"] = "wrapper_pending"
            entry["class"] = None
            entry["method"] = None

            # Generate parameter placeholders from CHK param count
            params = []
            for i in range(1, chk_info["chk_params"] + 1):
                param_entry = {"index": i, "name": f"param{i}", "type": "string"}
                examples_key = str(i)
                if func_name in param_examples and examples_key in param_examples[func_name]:
                    param_entry["examples"] = param_examples[func_name][examples_key]
                params.append(param_entry)

            entry["parameters"] = params
            entry["otm_config"] = {
                "dll": "MASHA_Wrapper.dll",
                "class": None,
                "function": func_name,
                "note": "Wrapper method not yet implemented",
            }

        functions[func_name] = entry

    # Also add any functions found in TXT files but NOT in CHK.TBL
    for func_name, count in usage_counts.items():
        if func_name not in functions and not func_name.startswith("CMD_"):
            functions[func_name] = {
                "chk_index": None,
                "chk_code": None,
                "chk_params": None,
                "description": "",
                "usage_count": count,
                "category": "unknown",
                "class": None,
                "method": None,
                "otm_config": {
                    "dll": None,
                    "class": None,
                    "function": func_name,
                    "note": "Function found in TXT files but not in CHK.TBL",
                },
            }

    # Add CMD_* entries as unresolvable
    for func_name, count in usage_counts.items():
        if func_name.startswith("CMD_"):
            functions[func_name] = {
                "chk_index": None,
                "chk_code": None,
                "chk_params": None,
                "description": "",
                "usage_count": count,
                "category": "unresolvable",
                "class": None,
                "method": None,
                "otm_config": None,
            }

    return functions


def main():
    print("=== MASHA Function Mapping Builder ===\n")

    # Step 1: Parse CHK.TXT
    print(f"Reading CHK.TXT from: {CHK_FILE}")
    chk_functions = parse_chk_file(CHK_FILE)
    print(f"  Found {len(chk_functions)} function definitions\n")

    # Step 2: Parse C# wrapper files
    print(f"Reading C# files from: {WRAPPER_DIR}")
    csharp_classes = parse_csharp_files(WRAPPER_DIR)
    total_methods = sum(len(c["methods"]) for c in csharp_classes.values())
    print(f"  Found {len(csharp_classes)} classes with {total_methods} methods:")
    for cls_name, cls_info in sorted(csharp_classes.items()):
        methods = ", ".join(sorted(cls_info["methods"].keys()))
        print(f"    {cls_name} ({cls_info['file']}): {methods}")
    print()

    # Step 3: Scan TXT_OUTPUT files
    print(f"Scanning TXT_OUTPUT files from: {TXT_OUTPUT_DIR}")
    usage_counts, param_examples = scan_txt_output_usage(TXT_OUTPUT_DIR)
    print(f"  Scanned files, found {len(usage_counts)} unique function names")
    print(f"  Total function calls: {sum(usage_counts.values())}\n")

    # Step 4: Build mapping
    print("Building function mapping...")
    functions = build_function_mapping(chk_functions, csharp_classes, usage_counts, param_examples)

    # Categorize and report
    categories = defaultdict(list)
    for name, info in functions.items():
        categories[info["category"]].append(name)

    print(f"\nFunction categories:")
    for cat, funcs in sorted(categories.items()):
        print(f"  {cat}: {len(funcs)} functions")
        if cat == "wrapper":
            for f in sorted(funcs):
                info = functions[f]
                mismatch = " [SIGNATURE MISMATCH]" if "signature_mismatch" in info else ""
                print(f"    - {f} ({info['class']}.{info['method']}){mismatch}")

    # Report signature mismatches
    mismatches = {k: v for k, v in functions.items() if "signature_mismatch" in v}
    if mismatches:
        print(f"\nSignature mismatches ({len(mismatches)}):")
        for name, info in sorted(mismatches.items()):
            m = info["signature_mismatch"]
            print(f"  {name}: CHK={m['chk_params']} params, C#={m['cs_input_params']} input params")

    # Top functions by usage
    print("\nTop 20 functions by usage:")
    sorted_by_usage = sorted(functions.items(), key=lambda x: x[1].get("usage_count", 0), reverse=True)
    for name, info in sorted_by_usage[:20]:
        cat = info["category"]
        count = info.get("usage_count", 0)
        print(f"  {count:5d}x  {name:20s}  [{cat}]")

    # Step 5: Build output
    mapping_output = {
        "version": "1.0",
        "generated_by": "build_mapping.py",
        "dll_path": "MASHA_Wrapper.dll",
        "namespace": "MASHA_Wrapper",
        "source_files": {
            "chk_file": str(CHK_FILE),
            "tol_file": str(TOL_FILE),
            "wrapper_dir": str(WRAPPER_DIR),
            "txt_output_dir": str(TXT_OUTPUT_DIR),
        },
        "categories": {
            "wrapper": "Function implemented in MASHA_Wrapper.dll - configure in OTM with DLL/Class/Function",
            "wrapper_pending": "Hardware function not yet in wrapper - needs C# implementation",
            "otm_flow": "OTM-internal flow control - no DLL call, configure via OTM UI",
            "unresolvable": "CMD_* artifact from binary conversion - skip",
            "unknown": "Found in TXT files but not in CHK.TBL catalog",
        },
        "wrapper_classes": {
            cls_name: {
                "file": cls_info["file"],
                "methods": sorted(cls_info["methods"].keys()),
            }
            for cls_name, cls_info in sorted(csharp_classes.items())
        },
        "statistics": {
            "total_chk_functions": len(chk_functions),
            "total_wrapper_methods": total_methods,
            "total_txt_unique_functions": len(usage_counts),
            "total_txt_function_calls": sum(usage_counts.values()),
            "category_counts": {cat: len(funcs) for cat, funcs in categories.items()},
            "signature_mismatches": len(mismatches),
        },
        "functions": dict(sorted(functions.items())),
    }

    # Write function_mapping.json
    mapping_path = OUTPUT_DIR / "function_mapping.json"
    with open(mapping_path, "w", encoding="utf-8") as f:
        json.dump(mapping_output, f, indent=2, ensure_ascii=False)
    print(f"\nWritten: {mapping_path}")

    # Step 6: Parse and write tolerance mapping
    print(f"\nReading TOL.TXT from: {TOL_FILE}")
    tolerances = parse_tol_file(TOL_FILE)
    print(f"  Found {len(tolerances)} tolerance definitions")

    tol_output = {
        "version": "1.0",
        "generated_by": "build_mapping.py",
        "source_file": str(TOL_FILE),
        "total_tolerances": len(tolerances),
        "tolerances": tolerances,
    }

    tol_path = OUTPUT_DIR / "tolerance_mapping.json"
    with open(tol_path, "w", encoding="utf-8") as f:
        json.dump(tol_output, f, indent=2, ensure_ascii=False)
    print(f"Written: {tol_path}")

    print("\n=== Done! ===")


if __name__ == "__main__":
    main()
