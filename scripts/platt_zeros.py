"""Parse Platt's compressed zeta-zero files (LMFDB, /riemann-zeta-zeros/data).

Format (from the LMFDB example `platt_zeros.py`):
  * first 8 bytes: uint64 number_of_blocks
  * each block: 32-byte header  (double t0, double t1, uint64 Nt0, uint64 Nt1),
    followed by Nt1-Nt0 records of 13 bytes:  struct 'QIB'  (z1: u64, z2: u32, z3: u8)
    Z is a running sum:  Z += (z3 << 96) + (z2 << 64) + z1 ;  gamma = t0 + Z * 2^-101.
  * the zeros stored are those with imaginary part in [t0, t1).

Usage:  python platt_zeros.py <file.dat> <out.npy>
"""
import struct
import sys
import numpy as np


def load(path):
    with open(path, 'rb') as f:
        nb = struct.unpack('Q', f.read(8))[0]
        out = []
        for _ in range(nb):
            t0, t1, N0, N1 = struct.unpack('ddQQ', f.read(32))
            Z = 0
            for _ in range(N1 - N0):
                z1, z2, z3 = struct.unpack('QIB', f.read(13))
                Z += (z3 << 96) + (z2 << 64) + z1
                out.append(t0 + Z * 2.0 ** -101)
        return np.array(out)


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else '../../references/zeros_236000.dat'
    dst = sys.argv[2] if len(sys.argv) > 2 else '.zeros236k.npy'
    g = load(src)
    np.save(dst, g)
    print(f'{len(g)} zeros, first {g[0]:.6f}, last {g[-1]:.6f}')
