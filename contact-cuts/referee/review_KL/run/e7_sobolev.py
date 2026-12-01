"""E7: Sobolev weights s = 2, 3, 4 (max weight), two-gap lattice: contact cuts vs cuts beside the gaps."""
import sys
import kls                      # installs the maxs{s} kernels
import e2_twogaps as e2
from multiprocessing import Pool
if __name__ == "__main__":
    Ls = [float(x) for x in sys.argv[1].split(",")]; ks = [int(x) for x in sys.argv[2].split(",")]
    ds = [float(x) for x in sys.argv[3].split(",")]; ws = sys.argv[4].split(",")
    jobs = [(L, k, d, w) for L in Ls for k in ks for d in ds for w in ws]
    with Pool(int(sys.argv[5]) if len(sys.argv) > 5 else 3) as p:
        for r in p.imap(e2.run, jobs): print(r, flush=True)
