
import json
import os
import platform
import shutil
import importlib.util


def run_diagnostics(config_path=None):

    report = {
        "python_version": platform.python_version(),
        "operating_system": platform.system(),
        "disk_space": {},
        "environment_variables": {},
        "developer_tools": {},
        "dependencies": {},
        "errors": []
    }

    # Disk space check
    try:
        disk = shutil.disk_usage(os.getcwd())

        report["disk_space"] = {
            "total_gb": round(disk.total / (1024 ** 3), 2),
            "free_gb": round(disk.free / (1024 ** 3), 2)
        }

    except OSError as error:
        report["errors"].append(str(error))

    # Environment variables check
    for name in ["PATH", "HOME", "USER"]:
        report["environment_variables"][name] = (
            "SET" if os.environ.get(name) else "NOT SET"
        )

    # Developer tools check
    for tool in ["git", "python", "pip"]:
        report["developer_tools"][tool] = (
            shutil.which(tool) or "NOT FOUND"
        )

    # Configuration file check
    if config_path:

        try:
            with open(config_path, "r", encoding="utf-8") as file:
                config = json.load(file)

            if not isinstance(config, dict):
                raise ValueError("Configuration must be a JSON object")

            modules = config.get("required_modules", [])

            if not isinstance(modules, list):
                raise ValueError("required_modules must be a list")

            for module in modules:

                if not isinstance(module, str):
                    raise ValueError("Module name must be a string")

                report["dependencies"][module] = (
                    "INSTALLED"
                    if importlib.util.find_spec(module)
                    else "MISSING"
                )

        except FileNotFoundError:
            report["errors"].append(
                f"Configuration file not found: {config_path}"
            )

        except (json.JSONDecodeError, ValueError) as error:
            report["errors"].append(str(error))

    return report
