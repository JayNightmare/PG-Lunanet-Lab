# Practical Lab: Building a Digital Communication Link

## Learning outcomes

By the end of this lab you will be able to:

1. Explain how spreading codes allow ranging and multiple access (CDMA).
2. Build a transmit chain: CRC → FEC → framing → BPSK spreading → baseband IQ.
3. Model an AWGN channel with frequency and timing offsets.
4. Recover data with correlation-based sync, de-spreading and decoding.
5. Measure BER vs Eb/N0 and quantify coding gain.

## Prerequisites

- No prior Python is assumed. NumPy, Matplotlib and Jupyter are provided.
- Background: BPSK, SNR / Eb/N0. Basic linear algebra over GF(2) helps but is not required.

## Setup (2 minutes)

**Recommended:** open the repo in GitHub Codespaces (Code > Codespaces > Create codespace on main). Everything is installed. Open `src/LunaNet Lab Notebook Skeleton.ipynb` and select the `.venv` Python kernel.

**Local:** install Python 3.12 or newer, then from the repo folder:

```bash
pip install uv
uv sync
uv run lunanet-lab check    # should end with "Environment ready."
uv run lunanet-lab start    # opens the notebook in JupyterLab
```

On Windows, if `uv` is not found, use `python -m pip install uv` and `python -m uv sync`.

## Schedule

| Session | Content |
| --- | --- |
| 8 Dec, 10:00-12:00 | Python refresher using signals: run cells, NumPy arrays, bits to +/-1, plotting. Start Part 1 (`lfsr`). |
| 8 Dec, 13:00-17:00 | Recap (30-60 min). Finish Part 1 (codes and correlation), then `spread`, `awgn` and `despread`, then the noiseless round-trip check. Break 30-40 min. |
| 15 Dec, 13:00-17:00 | Part 3 channel impairments (constellation, frequency offset), Part 5 BER sweeps and theory overlay, Part 6 discussion. Break 30-40 min. Debugging challenge and frequency-offset work are stretch. |

Cells marked `# TODO` are yours to complete. Do not edit cells marked `# PROVIDED`. Check cells tell you whether your code works before you move on.

## Part 1: Spreading codes (20 min)

- Complete `lfsr()` and `correlate()`, then run the Part 1 check. Change the taps or shift in `gold()` to make your own code.
- **Q1.** What is the peak-to-sidelobe ratio of your autocorrelation? How does it scale with code length N?
- **Q2.** Why do Gold codes, rather than plain m-sequences, give low cross-correlation between satellites?

## Part 2: Transmitter (40 min)

- Complete `spread()`. CRC-24Q and Hamming(7,4) are provided in `lunanet_lab/helpers.py`.
- Check: the noiseless round-trip check must pass before Part 5.
- **Q3.** What is the code rate of your FEC? How does it change Eb relative to Es?

## Part 3: Channel (30 min)

- Complete `awgn()` using Eb/N0, the code rate and the spreading factor.
- Add a frequency offset and a sample delay.
- Note: with `f_off=1e-4` the receiver has no phase tracking, so decoding fails even at high SNR. That is the point of Q4.
- **Q4.** Plot the constellation at 0 dB and 10 dB. What does a frequency offset do to it?

## Part 4: Receiver (50 min)

- Complete `despread()`. Frame sync and Hamming decoding are provided.
- **Q5.** At what Eb/N0 does frame sync start to fail? Why does it fail before the data decoder does?

### Debugging challenge

`buggy_crc24q()` (stretch task) contains one seeded bug (a tap/polynomial error, as in the real BCH issue found during development). Find it using only test vectors and explain how you found it.

## Part 5: BER vs Eb/N0 (30 min)

- Write and run `ber_sweep()` from 0 to 10 dB for coded and uncoded links (stops at 100 bit errors or 2000 frames per point).
- Overlay the theoretical BPSK curve \( P_b = Q(\sqrt{2E_b/N_0}) \).
- **Q6.** At which Eb/N0 do the coded and uncoded curves cross? Why is hard-decision Hamming(7,4) worse than uncoded at low Eb/N0? What would LDPC (as used in LSIS-AFS) change?

## Part 6: Discussion (10 min)

- A lunar link is ~384,000 km; a terrestrial link is ~10 km. Estimate the free-space path-loss difference in dB.
- Which parts of your chain would change for a terrestrial cellular link, and which would not?

## Assessment (submit within 1 week)

1. Completed notebook, all cells running top to bottom.
2. One BER plot (coded, uncoded, theory), labelled axes, log-scale BER.
3. Write-up, max 2 pages: answers to Q1–Q6 and what the coded versus uncoded curves show. Include the debugging challenge if you attempted it.

| Criterion                                          | Weight |
| -------------------------------------------------- | ------ |
| Working chain (round-trip check passes)            | 30%    |
| BER plot (coded, uncoded, theory) and analysis     | 30%    |
| Written answers                                    | 30%    |
| Stretch (debugging challenge, sync, soft decoding) | 10%    |

## Stretch

- Implement `crc24q` yourself and find the seeded bug in `buggy_crc24q`.
- Implement frame sync by correlation, and explain why the search window is limited.
- Add soft-decision Hamming decoding and compare the BER curve.

## References

- NASA, LunaNet Signal-In-Space Recommended Standard – Augmented Forward Signal (LSIS-AFS).
- CCSDS 131.0-B, TM Synchronization and Channel Coding.
- Proakis & Salehi, Digital Communications, 5th ed., ch. 4 and 7.

## Glossary

- **Bit** - 0/1 of the message
- **Chip** - one tiny piece of the spreading code. 1 bit is sent as 31 chips
- **Spreading Code** - fixed 31-long pattern of +1/-1. Multiply each bit by it. Each Satelite gets is own pattern
- **Correlation** - Same pattern lined up gives a big number; anything else gives a small one
- **Gold Code** - family of codes built from two shift registers, chosen so different codes look very unalike
- **LFSR** - Linear Feedback Shift Register, shift register that makes the pattern. Shifts bits along, XOR a few positions, feed the results back in
- **LDPC** - Low-Density Parity-Check code, a type of error-correcting code with sparse parity-check matrix, used for reliable communication over noisy channels
- **Tap** - specific position in an LFSR used to generate the feedback bit
- **BPSK** - bit 0 becomes + 1, bit 1 becomes -1
- **Eb/N0** - signal energy per bit divided by noise level, in dB. Higher is cleaner
- **AWGN** - Random Noise added to every sample
- **BER** - bit error rate
- **FEC/Hamming(7,4)** - add 3 extra bits to every 4 so one wrong bit in 7 can be fixed
- **CRC** - checksum which says if the message is received correctly
- **Frame sync** - finding where the message starts, by looking for a known 16-bit marker
