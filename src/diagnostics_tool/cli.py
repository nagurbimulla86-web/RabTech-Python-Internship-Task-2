
import argparse
import json
import sys

from diagnostics_tool.diagnostics import run_diagnostics


def main():
    parser = argparse.ArgumentParser(
        description="RabTech Developer Environment Diagnostics Tool"
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Display report in JSON format"
    )

    parser.add_argument(
        "--config",
        help="Path to JSON configuration file"
    )

    args = parser.parse_args()

    report = run_diagnostics(args.config)

    if args.json:
        print(json.dumps(report, indent=4))
    else:
        print("\n=== RABTECH DIAGNOSTICS REPORT ===")
        print("Python Version:", report["python_version"])
        print("Operating System:", report["operating_system"])

        print("\nDisk Space:")
        for key, value in report["disk_space"].items():
            print(f"{key}: {value}")

        print("\nEnvironment Variables:")
        for key, value in report["environment_variables"].items():
            print(f"{key}: {value}")

        print("\nDeveloper Tools:")
        for key, value in report["developer_tools"].items():
            print(f"{key}: {value}")

        print("\nDependencies:")
        for key, value in report["dependencies"].items():
            print(f"{key}: {value}")

        print("\nErrors:")
        if report["errors"]:
            for error in report["errors"]:
                print("-", error)
        else:
            print("No errors found.")

    missing = any(
        value == "MISSING"
        for value in report["dependencies"].values()
    )

    return 1 if report["errors"] or missing else 0


if __name__ == "__main__":
    sys.exit(main())
