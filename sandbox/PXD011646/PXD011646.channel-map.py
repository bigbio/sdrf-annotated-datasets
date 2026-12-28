#!/usr/bin/env python3
"""Recover the TMT6 channel-to-strain map of PXD011646 from public files.
Usage: python -I PXD011646.channel-map.py <dir>
<dir> holds the three deposited *_PSMs.txt files and Supplementary Data S1 (mmc1.xlsx)."""
import collections, csv, itertools, math, statistics, sys, openpyxl

d = sys.argv[1].rstrip("/") + "/"
ch = ["126", "127", "128", "129", "130", "131"]
files = {1: "20180324_QEHF_JC_11168pgl1_TMT_F_PSMs.txt",
         2: "20180324_QEHF_JC_11168pgl2_TMT_F_PSMs.txt",
         3: "20180324_QEHF_JC_11168pgl3_TMT_PSMs.txt"}
rows = list(openpyxl.load_workbook(d + "mmc1.xlsx", read_only=True)["Data S1"].iter_rows(values_only=True))
acc = rows[1].index("Master Protein Accessions")
pub = {r[acc]: r for r in rows[2:] if r[acc]}

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

for plex, name in files.items():
    total = [0.0] * 6
    prot = collections.defaultdict(lambda: [0.0] * 6)
    for x in csv.DictReader(open(d + name), delimiter="\t"):
        a = x["Master Protein Accessions"]
        if not a or ";" in a:
            continue
        for i, c in enumerate(ch):
            v = float(x["Abundance: " + c] or 0)
            total[i] += v
            prot[a][i] += v
    mean = sum(total) / 6
    norm = {a: [v[i] * mean / total[i] for i in range(6)] for a, v in prot.items()}

    def score(wt, ko, co, rep):
        diff = []
        for a, r in pub.items():
            if a not in norm:
                continue
            n = norm[a]
            w = n[wt[0]] + n[wt[1]]
            for base, pair in ((0, ko), (6, co)):
                # log2 ratio columns: ko/WT at 0,2,4; complemented/WT at 6,8,10
                p = num(r[base + 2 * (rep - 1)])
                q = n[pair[0]] + n[pair[1]]
                if p is not None and w > 0 and q > 0:
                    diff.append(abs(math.log2(q / w) - p))
        return statistics.median(diff)

    res = []
    for wt in itertools.combinations(range(6), 2):
        rest = [i for i in range(6) if i not in wt]
        for ko in itertools.combinations(rest, 2):
            co = tuple(i for i in rest if i not in ko)
            res.append((score(wt, ko, co, plex), wt, ko, co))
    res.sort()
    print(f"plex pgl{plex}: best and second of {len(res)} assignments (median |log2 difference| to Data S1 replicate {plex})")
    for s, wt, ko, co in res[:2]:
        print(f"  {s:.4f}  WT={[ch[i] for i in wt]} dpglB={[ch[i] for i in ko]} dpglB::pglB={[ch[i] for i in co]}")
    best = res[0]
    print("  best assignment against each published replicate: " +
          ", ".join(f"{k}: {score(best[1], best[2], best[3], k):.4f}" for k in (1, 2, 3)))
