# Practical Lab: Building a Digital Communication Link

## Learning outcomes

By the end of this lab you will be able to:

1. Explain how spreading codes allow ranging and multiple access (CDMA).
2. Build a transmit chain: CRC → FEC → framing → BPSK spreading → baseband IQ.
3. Model an AWGN channel with frequency and timing offsets.
4. Recover data with correlation-based sync, de-spreading and decoding.
5. Measure BER vs Eb/N0 and quantify coding gain.

## Prerequisites

- Python 3.12, NumPy, Matplotlib, Jupyter (provided in the lab image).
- Background: BPSK, SNR / Eb/N0, basic linear algebra over GF(2).

## Setup

Files provided: pyproject.toml, uv.lock, lunanet_lab/ (the helper CLI) and LunaNet Lab Notebook Skeleton.ipynb. Put them in one folder, then:

```bash
python3 -m venv .venv
source .venv/Scripts/activate  # or .venv/bin/activate on Linux
pip install uv==0.13.10
uv sync --locked               # installs the exact locked environment and CLI
```

### Using website interface

```bash
uv run lunanet-lab check         # verifies your environment
uv run lunanet-lab start         # opens the lab notebook in JupyterLab
```

### Using local interface

Open `src/LunaNet Lab Notebook Skeleton.ipynb` in VSCode, select the .venv kernel and start working through the notebook.

## Schedule

| Time | Part               | Task                                                               |
| ---- | ------------------ | ------------------------------------------------------------------ |
| 0:00 | 1. Spreading codes | Generate an m-sequence/Gold code; plot auto- and cross-correlation |
| 0:20 | 2. Transmitter     | CRC-24Q, (7,4) Hamming FEC, framing, BPSK spreading                |
| 1:00 | 3. Channel         | AWGN, carrier frequency offset, timing offset                      |
| 1:30 | 4. Receiver        | Frame sync by correlation, de-spread, decode, CRC check            |
| 2:20 | 5. BER sweep       | BER vs Eb/N0, coded vs uncoded, coding gain at BER = 1e-3          |
| 2:50 | 6. Discussion      | Terrestrial vs lunar link budgets                                  |

Cells marked `# TODO` are yours to complete. Do not edit cells marked `# PROVIDED`.

## Part 1: Spreading codes (20 min)

- Complete `lfsr()` and `correlate()`.
- **Q1.** What is the peak-to-sidelobe ratio of your autocorrelation? How does it scale with code length N?
- **Q2.** Why do Gold codes, rather than plain m-sequences, give low cross-correlation between satellites?

## Part 2: Transmitter (40 min)

- Complete `crc24q()`, `hamming74_encode()` and `spread()`.
- Check: the noiseless round-trip test must pass before you move on.
- **Q3.** What is the code rate of your FEC? How does it change Eb relative to Es?

## Part 3: Channel (30 min)

- Complete `awgn()` using Eb/N0, the code rate and the spreading factor.
- Add a frequency offset and a sample delay.
- **Q4.** Plot the constellation at 0 dB and 10 dB. What does a frequency offset do to it?

## Part 4: Receiver (50 min)

- Complete `frame_sync()`, `despread()` and `hamming74_decode()`.
- **Q5.** At what Eb/N0 does frame sync start to fail? Why does it fail before the data decoder does?

### Debugging challenge

`buggy_crc24q()` contains one seeded bug (a tap/polynomial error, as in the real BCH issue found during development). Find it using only test vectors and explain how you found it.

## Part 5: BER vs Eb/N0 (30 min)

- Run `ber_sweep()` from 0 to 10 dB for coded and uncoded links.
- Overlay the theoretical BPSK curve \( P_b = Q(\sqrt{2E_b/N_0}) \).
- **Q6.** Report the coding gain at BER = 1e-3. Why is hard-decision Hamming gain small? What would LDPC (as used in LSIS-AFS) achieve?

## Part 6: Discussion (10 min)

- A lunar link is ~384,000 km; a terrestrial link is ~10 km. Estimate the free-space path-loss difference in dB.
- Which parts of your chain would change for a terrestrial cellular link, and which would not?

## Assessment (submit within 1 week)

1. Completed notebook, all cells running top to bottom.
2. One BER plot (coded, uncoded, theory), labelled axes, log-scale BER.
3. Write-up, max 2 pages: answers to Q1–Q6, coding gain, and the debugging challenge.

| Criterion                         | Weight |
| --------------------------------- | ------ |
| Working chain (round trip + sync) | 30%    |
| BER plot and coding-gain analysis | 30%    |
| Written answers                   | 30%    |
| Debugging challenge               | 10%    |

## References

- NASA, LunaNet Signal-In-Space Recommended Standard – Augmented Forward Signal (LSIS-AFS).
- CCSDS 131.0-B, TM Synchronization and Channel Coding.
- Proakis & Salehi, Digital Communications, 5th ed., ch. 4 and 7.
