# Content check linking each PEAKS spectrum store (N.p) to a raw file.
# Usage: python -I match_scans.py 1.p 2.p 3.p head1 head2 head3
# headN = first 40,000,000 bytes of 19mdv070-VRW00N.raw (HTTP range request).
# For the first 300 MS2 spectra (>=20 peaks) of each store, looks for the spectrum's peaks as the
# little-endian float32 (m/z, intensity) pairs of a Thermo centroid packet, exact bytes, in each raw head.
import sys, struct, zlib

def spectra(f, limit=300):
    d = open(f, 'rb').read()
    n = int(d[d.find(b'<total_spectra>') + 15:d.find(b'</total_spectra>')])
    out = []
    for i in range(n):
        r = d[4096 + 71 * i:4096 + 71 * (i + 1)]
        _, _, scan, level = struct.unpack('>iiii', r[:16])
        pmz, _, _, rt = struct.unpack('>ffff', r[16:32])
        off, ln, npk = struct.unpack('>qii', r[42:58])
        if level != 2 or npk < 20:
            continue
        b = d[off:off + ln]
        if b[:2] == b'\x78\x01':
            b = zlib.decompress(b)
        mz = struct.unpack('>%df' % npk, b[:4 * npk])
        it = struct.unpack('>%df' % npk, b[4 * npk:8 * npk])
        out.append((scan, rt, pmz, [struct.pack('<ff', m, v) for m, v in zip(mz, it)]))
        if len(out) == limit:
            break
    return out

heads = [open(f, 'rb').read() for f in sys.argv[4:7]]
for i, f in enumerate(sys.argv[1:4], 1):
    sp = spectra(f)
    for j, h in enumerate(heads, 1):
        hits = []
        for scan, rt, pmz, pairs in sp:
            # 3 peaks spread over the spectrum must all occur, close together, as exact pairs
            picks = [pairs[len(pairs) // 4], pairs[len(pairs) // 2], pairs[3 * len(pairs) // 4]]
            p0 = h.find(picks[0])
            if p0 >= 0:
                window = h[max(0, p0 - 200000):p0 + 200000]
                if picks[1] in window and picks[2] in window:
                    hits.append((scan, round(rt, 4), round(pmz, 4), p0))
        print(f'{i}.p vs VRW00{j}: {len(hits)}/{len(sp)} MS2 spectra found'
              + (f'; first (scan, RT min, precursor m/z, byte offset): {hits[:3]}' if hits else ''))
