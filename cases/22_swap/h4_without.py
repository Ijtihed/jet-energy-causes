"""python h4_without.py FOLDER OUT.npz      A for K without the two events of NOTE_BEFORE_RESULT.md, and the jets as a table for the repository"""
import sys
import numpy as np
from h4_result import read, fit, verdict

t, n = read(sys.argv[1])
odd = np.isin(t[:, 0] % 10 ** 7, (962, 1458)) & (t[:, 0] // 10 ** 7 == 1)
for name, use in (("K", (1, 1, 0, 0)), ("N", (0, 0, 1, 1))):
    for text, keep in (("all", np.ones(len(t), bool)), ("without the two events", ~odd)):
        a, e = fit(t[keep], name, use=use)
        print(f"{name}, {text}: {keep.sum()} jets, A = {a:.3f} +- {e:.3f}   {verdict(a, e)}")
np.savez_compressed(sys.argv[2], jets=t)
