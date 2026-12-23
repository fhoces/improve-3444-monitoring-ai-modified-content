"""Step 4. The two deciding numbers again: sparse matrices and scipy's bounded optimiser, no code shared with step 3.
Usage: python3 -I 4_second_check.py <inputs> <work> <out>"""
import sys, re
import numpy as np, pandas as pd
from scipy import sparse
from scipy.optimize import minimize_scalar
inp, work, out = sys.argv[1:4]
human = pd.concat([pd.read_parquet(f'{work}/iclr_{y}.parquet') for y in range(2018, 2023)]).adj
ai = pd.read_parquet(f'{work}/gpt4_iclr.parquet').adj
kw = pd.read_parquet(f'{inp}/keywords.parquet')
kw = kw[kw.venue_id.isin([f'ICLR.cc/{y}/Conference' for y in range(2018, 2023)] + [f'ICLR_cc_{y}_Conference' for y in range(2018, 2023)])]
drop = {str(w).strip().lower().replace('-', '') for w in kw.keywords.explode().dropna()}
nh, na = human.str.split().explode().value_counts(), ai.str.split().explode().value_counts()
v = [w for w in nh.index[nh >= 5].intersection(na.index[na >= 3]) if w not in drop]
pos = {w: i for i, w in enumerate(v)}
p, q = nh[v].values / len(human), na[v].values / len(ai)
def matrix(s):
    ij = [(i, pos[w]) for i, t in enumerate(s) for w in t.split() if w in pos]
    r, c = map(np.array, zip(*ij))
    return sparse.csr_matrix((np.ones(len(r)), (r, c)), shape=(len(s), len(v)))
def loglik(X, share):        # equation 3 in full, both products
    return X @ np.log(share) + (np.log(1 - share).sum() - X @ np.log(1 - share))
with open(f'{out}/second_check.txt', 'w') as f:
    print('adjectives', len(v), file=f)
    for n in ('corl_2023', 'emnlp_2023'):
        X = matrix(pd.read_parquet(f'{work}/{n}.parquet').adj.tolist())
        lp, lq = loglik(X, p), loglik(X, q)
        r = minimize_scalar(lambda a: -np.logaddexp(np.log1p(-a) + lp, np.log(a) + lq).sum(), bounds=(1e-9, 1 - 1e-9), method='bounded', options=dict(xatol=1e-8))
        print(n, round(100 * r.x, 2), file=f)
