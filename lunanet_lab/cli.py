"""lunanet-lab: check the environment and open the lab notebook."""
import argparse
import importlib
import shutil
import subprocess
import sys
from pathlib import Path

NOTEBOOK = "LunaNet Lab Notebook Skeleton.ipynb"
REQUIRED = ["numpy", "matplotlib", "jupyterlab", "ipykernel"]


def find_notebook() -> Path | None:
    here = Path(__file__).resolve().parent.parent
    for p in (Path.cwd() / NOTEBOOK, Path.cwd() / "src" / NOTEBOOK, here / "src" / NOTEBOOK):
        if p.exists():
            return p
    return None


def check() -> int:
    ok = sys.version_info >= (3, 12)
    print(f"Python {sys.version.split()[0]}", "OK" if ok else "FAIL (need Python 3.12 or newer)")
    for pkg in REQUIRED:
        try:
            m = importlib.import_module(pkg)
            print(f"{pkg} {getattr(m, '__version__', '')} OK")
        except ImportError:
            print(f"{pkg} MISSING")
            ok = False
    jup = shutil.which("jupyter") is not None
    print("jupyter", "OK" if jup else "MISSING")
    ok &= jup
    nb = find_notebook()
    print("notebook", nb if nb else "NOT FOUND")
    ok &= nb is not None
    print("Environment ready." if ok else "Environment NOT ready: run `uv sync` or `pip install -e .` from the repo root.")
    return 0 if ok else 1


def start() -> int:
    nb = find_notebook()
    if nb is None:
        print(f"{NOTEBOOK} not found. Run this from the repo folder.")
        return 1
    return subprocess.call([sys.executable, "-m", "jupyterlab", str(nb)])


def main() -> int:
    p = argparse.ArgumentParser(prog="lunanet-lab", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="verify Python version, packages and notebook")
    sub.add_parser("start", help="open the lab notebook in JupyterLab")
    return check() if p.parse_args().cmd == "check" else start()


if __name__ == "__main__":
    sys.exit(main())
