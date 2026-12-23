"""Step 3. Occurrence shares p and q (paper, section 3.5), then alpha by maximum likelihood (equation 2).
Usage: python3 -I 3_estimate.py <inputs> <work> <out>"""
import sys, re, collections
import numpy as np, pandas as pd
IN, WORK, OUT = sys.argv[1:4]
rng = np.random.default_rng(3444)
load = lambda n: pd.read_parquet(f'{WORK}/{n}.parquet').adj.str.split(' ').map(lambda x: [w for w in x if w]).tolist()
S = {}
def get(n):
    if n not in S: S[n] = load(n)
    return S[n]

HUMAN = ['iclr_2018', 'iclr_2019', 'iclr_2020', 'iclr_2021', 'iclr_2022']
k = pd.read_parquet(f'{IN}/keywords.parquet')
k = k[k.venue_id.str.contains(r'ICLR.cc.20(?:18|19|20|21|22)')]   # the set checked in step 2
ph = {str(x).lower().strip().replace('-', '') for r in k.keywords if r is not None for x in r}
ONE = {p for p in ph if re.fullmatch(r'[a-z]+', p)}
INSIDE = {w for p in ph for w in re.findall(r'[a-z]+', p)}

def count(names):
    c = collections.Counter(); n = 0
    for m in names:
        for s in get(m): c.update(s)
        n += len(get(m))
    return c, n

def model(ai, removed=ONE, min_h=5, min_a=3, smooth=False):
    (ch, nh), (ca, na) = count(HUMAN), count(ai)
    if smooth:
        V = [w for w in set(ch) | set(ca) if w not in removed]
        p = np.array([(ch[w] + .5) / (nh + 1) for w in V]); q = np.array([(ca[w] + .5) / (na + 1) for w in V])
    else:
        V = [w for w in ch if w not in removed and ch[w] >= min_h and ca.get(w, 0) >= min_a]
        p = np.array([ch[w] / nh for w in V]); q = np.array([ca[w] / na for w in V])
    lor = np.log(q / (1 - q)) - np.log(p / (1 - p))
    return dict(w=dict(zip(V, lor)), c=float((np.log1p(-q) - np.log1p(-p)).sum()), V=V, lor=lor, nh=nh, na=na)

def ratio(m, sents):               # log Q(x) - log P(x) for each sentence, equation 3
    w = m['w']; return m['c'] + np.array([sum(w.get(t, 0.) for t in s) for s in sents])

def fit(e, n=None):                # e = Q/P - 1; the log-likelihood is concave in alpha, so its slope is bisected
    g = (lambda a: (n * e / (1 + a * e)).sum()) if n is not None else (lambda a: (e / (1 + a * e)).sum())
    if g(0.) <= 0: return 0.
    if g(1 - 1e-12) >= 0: return 1.
    lo, hi = 0., 1.
    while hi - lo > 1e-7:
        a = (lo + hi) / 2
        if g(a) > 0: lo = a
        else: hi = a
    return (lo + hi) / 2

def alpha(m, sents, boot=0):
    e = np.expm1(ratio(m, sents)); a = fit(e)
    if not boot: return a, None
    u, c = np.unique(np.round(e, 9), return_counts=True); N = c.sum()
    b = [fit(u, rng.multinomial(N, c / N)) for _ in range(boot)]
    return a, float(np.subtract(*np.percentile(b, [97.5, 2.5])) / 2)

if __name__ == '__main__':
    M = model(['gpt4_iclr'])
    print('vocabulary', len(M['V']), 'human sentences', M['nh'], 'AI sentences', M['na'])
    pd.DataFrame({'adjective': M['V'], 'log_odds_ratio': M['lor']}).sort_values('log_odds_ratio', ascending=False).to_csv(f'{OUT}/adjectives.csv', index=False)
    # validation first (paper, section 3.6): mixes with a known share, GPT-4 reviews of NeurIPS 2022 papers held out
    ai = ratio(M, get('gpt4_neurips')); rows = []
    for v in ['iclr_2023', 'neurips_2022', 'corl_2022']:
        h = ratio(M, get(v)); n = len(h)
        for t in np.arange(0, .2501, .025):
            k1 = int(round(t * n)); est = []
            for _ in range(20):
                est.append(fit(np.expm1(np.r_[rng.choice(ai, k1), rng.choice(h, n - k1)])))
            rows.append((v, round(100 * t, 1), round(100 * np.mean(est), 2)))
    pd.DataFrame(rows, columns=['corpus', 'true_share', 'estimated_share']).to_csv(f'{OUT}/validation.csv', index=False)
    PAPER = {'neurips_2021': 1.6, 'neurips_2022': 1.9, 'neurips_2023': 9.1, 'iclr_2023': 1.6, 'iclr_2024': 10.6, 'corl_2021': 2.4, 'corl_2022': 2.4, 'corl_2023': 6.5, 'emnlp_2023': 16.9}
    res = []
    for v, p in PAPER.items():
        a, ci = alpha(M, get(v), 1000); res.append((v, p, round(100 * a, 2), round(100 * ci, 2)))
        print(res[-1], flush=True)
    pd.DataFrame(res, columns=['corpus', 'paper', 'ours', 'half_interval']).to_csv(f'{OUT}/table7.csv', index=False)
    VAR = {'main': {}, 'words inside keywords removed': dict(removed=INSIDE), 'no keyword removed': dict(removed=set()),
           'no minimum count': dict(min_h=1, min_a=1), 'all adjectives, half a count added': dict(smooth=True),
           'AI reference: both conferences': dict(ai=['gpt4_iclr', 'gpt4_neurips']), 'AI reference: GPT-3.5': dict(ai=['gpt35_iclr'])}
    out = []
    for name, kw in VAR.items():
        kw = dict(kw); m = model(kw.pop('ai', ['gpt4_iclr']), **kw)
        out.append([name, len(m['V'])] + [round(100 * alpha(m, get(v))[0], 2) for v in ['corl_2022', 'corl_2023', 'emnlp_2023', 'iclr_2023', 'iclr_2024']])
        print(out[-1], flush=True)
    pd.DataFrame(out, columns=['variant', 'adjectives', 'corl_2022', 'corl_2023', 'emnlp_2023', 'iclr_2023', 'iclr_2024']).to_csv(f'{OUT}/variants.csv', index=False)
