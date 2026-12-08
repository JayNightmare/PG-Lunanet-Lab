"""Provided building blocks for the LunaNet lab (students may read, not required to write)."""
import numpy as np

CRC24Q_POLY = 0x1864CFB
SYNC = np.array([1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0], dtype=np.uint8)
G = np.array([[1,0,0,0,1,1,0],[0,1,0,0,1,0,1],[0,0,1,0,0,1,1],[0,0,0,1,1,1,1]], dtype=np.uint8)
H = np.array([[1,1,0,1,1,0,0],[1,0,1,1,0,1,0],[0,1,1,1,0,0,1]], dtype=np.uint8)
RATE = 4 / 7


def crc24q(bits):
    """24 CRC bits (uint8 array, MSB first) for a 0/1 bit array."""
    crc = 0
    for b in bits:
        top = ((crc >> 23) & 1) ^ int(b)
        crc = (crc << 1) & 0xFFFFFF
        if top:
            crc ^= CRC24Q_POLY & 0xFFFFFF
    return np.array([(crc >> (23 - i)) & 1 for i in range(24)], dtype=np.uint8)


def hamming74_encode(bits):
    return ((np.asarray(bits, dtype=np.uint8).reshape(-1, 4) @ G) % 2).astype(np.uint8).ravel()


def hamming74_decode(bits):
    r = np.asarray(bits, dtype=np.uint8).reshape(-1, 7).copy()
    syn = (r @ H.T) % 2
    for i, s in enumerate(syn):
        if s.any():
            for j in range(7):
                if np.array_equal(H[:, j], s):
                    r[i, j] ^= 1
                    break
    return r[:, :4].ravel()


def frame_sync(rx, code, window=200):
    """Start index of the frame: |correlation| against the spread SYNC word."""
    ref = (1 - 2 * SYNC.astype(int))[:, None] * np.asarray(code)[None, :]
    ref = ref.ravel()
    seg = rx[: window + len(ref)]
    scores = [abs(np.dot(seg[k : k + len(ref)], ref)) for k in range(window)]
    return int(np.argmax(scores))
