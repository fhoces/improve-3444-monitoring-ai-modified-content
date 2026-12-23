"""Step 2. Which reading of "technical keywords" keeps the adjectives that the paper prints (Table 2)? No alpha is computed here.
Usage: python3 -I 2_vocabulary_check.py <inputs> <work>"""
import sys, os, re, collections
import pandas as pd
IN, WORK = sys.argv[1:3]
T2 = open(f'{os.path.dirname(os.path.abspath(__file__))}/table2_adjectives.txt').read()
if T2.startswith('PASTE HERE'): raise SystemExit("code/table2_adjectives.txt: paste the 100 adjectives of the paper's Table 2 (page 16) first")
T2 = T2.split()
k = pd.read_parquet(f'{IN}/keywords.parquet')
k = k[k.venue_id.str.contains(r'ICLR.cc.20(?:18|19|20|21|22)|ICLR_cc_20(?:18|19|20|21|22)')]
ph = collections.Counter(str(x).lower().strip() for r in k.keywords if r is not None for x in r)
words = collections.Counter(w for p in ph for w in set(re.findall(r'[a-z]+', p.replace('-', ''))))
single = {p.replace('-', '') for p in ph if re.fullmatch(r'[a-z\-]+', p)}
print('papers', len(k), 'distinct keywords', len(ph), 'words inside', len(words), 'one-word keywords', len(single))
print('Table 2 words read', len(T2))
print('lost if every word inside a keyword is removed:', sum(w in words for w in T2), [w for w in T2 if w in words])
print('lost if only a keyword that is itself one word is removed:', sum(w in single for w in T2), [w for w in T2 if w in single])
