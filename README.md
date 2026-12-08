# LunaNet Lab: Building a Digital Communication Link

Practical lab for MSc students at Kingston University. You build a small spread-spectrum link in Python: generate spreading codes, transmit, add noise, receive, and measure bit error rate (BER) against Eb/N0.

No prior Python is assumed. Concepts follow NASA's LunaNet LSIS-AFS signal, but you do not need that repository.

## Start in 2 minutes

**Recommended: GitHub Codespaces** (nothing to install)

1. Open [this repo in Codespaces](https://codespaces.new/JayNightmare/PG-Lunanet-Lab).
2. Wait for the setup to finish. The terminal should end with `Environment ready.`
3. Open `src/LunaNet Lab Notebook Skeleton.ipynb` and select the `.venv` Python kernel.

**Local**

Install Python 3.12 or newer, then from this folder:

```bash
pip install uv
uv sync
uv run lunanet-lab check    # should end with "Environment ready."
uv run lunanet-lab start    # opens the notebook in JupyterLab
```

On Windows, if `uv` is not found, use `python -m pip install uv` and `python -m uv sync`.

## How to work through the notebook

- Run cells top to bottom with Shift+Enter.
- Cells marked `# PROVIDED` are ready to run. Do not edit them.
- Cells marked `# TODO` are yours to complete.
- Check cells tell you whether your code works before you move on.
- Questions Q1 to Q6 and the assessment are in the [handout](docs/LunaNet%20Lab%20Handout.md).

## Folder map

| Path | Contents |
|---|---|
| `src/LunaNet Lab Notebook Skeleton.ipynb` | The lab notebook |
| `docs/LunaNet Lab Handout.md` | Handout, questions and assessment |
| `lunanet_lab/helpers.py` | Provided CRC, Hamming coding and frame sync |
| `lunanet_lab/cli.py` | The `lunanet-lab check` and `lunanet-lab start` commands |
| `pyproject.toml`, `uv.lock` | Locked environment |

## Troubleshooting

- `lunanet-lab check` reports a missing package: run `uv sync` from the repo root.
- Notebook cannot find `lunanet_lab`: select the `.venv` kernel and restart it.
- Stuck on a TODO: ask the instructor.
