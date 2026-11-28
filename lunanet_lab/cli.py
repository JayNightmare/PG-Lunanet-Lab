import argparse
import importlib
import shutil
import subprocess
import sys
from pathlib import Path

NOTEBOOK = "LunaNet Lab Notebook Skeleton.ipynb"
REQUIRED = ["numpy", "matplotlib", "jupyterlab", "ipykernel"]


def check() -> int:
    ok = True
    print(
        f"Python {sys.version.split()[0]}",
        "OK" if sys.version_info >= (3, 12) else "FAIL (need Python 3.12)",
    )
    ok &= (3, 12) <= sys.version_info < (3, 13)
    for pkg in REQUIRED:
        try:
            m = importlib.import_module(pkg)
            print(f"{pkg} {getattr(m, '__version__', '')} OK")
        except ImportError:
            print(f"{pkg} MISSING")
            ok = False
    print("jupyter", "OK" if shutil.which("jupyter") else "MISSING")
    ok &= shutil.which("jupyter") is not None
    print(
        "Environment ready." if ok else "Environment NOT ready: run `pip install -e .`"
    )
    return 0 if ok else 1


def start() -> int:
    nb = Path(NOTEBOOK)
    if not nb.exists():
        print(f"{NOTEBOOK} not found. Run this from the lab folder.")
        return 1
    return subprocess.call(["jupyter", "lab", str(nb)])


def main() -> int:
    p = argparse.ArgumentParser(prog="lunanet-lab", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="verify Python version and packages")
    sub.add_parser("start", help=f"open {NOTEBOOK} in JupyterLab")
    args = p.parse_args()
    return check() if args.cmd == "check" else start()


if __name__ == "__main__":
    sys.exit(main())
