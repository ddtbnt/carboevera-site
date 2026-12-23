"""Build the site for the visual check with the same commands the Pages workflow uses.

Reads the `run` steps of .github/workflows/pages.yml up to the upload step, so the
check always sees the pages readers get. Run from the repository root.
"""
from pathlib import Path
import subprocess
import sys

import yaml

WORKFLOW = Path(".github/workflows/pages.yml")


def main():
    steps = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))["jobs"]["deploy"]["steps"]
    commands = []
    for step in steps:
        if "upload-pages-artifact" in step.get("uses", ""):
            break
        if "run" in step:
            commands.append((step.get("name", "step"), step["run"]))
    if not commands:
        sys.exit(f"No build steps found in {WORKFLOW}")
    for name, run in commands:
        print(f"::group::{name}", flush=True)
        subprocess.run(["bash", "-e", "-c", run], check=True)
        print("::endgroup::", flush=True)


if __name__ == "__main__":
    main()
