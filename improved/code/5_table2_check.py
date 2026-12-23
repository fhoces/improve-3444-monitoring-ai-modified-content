"""Step 5. The 100 adjectives printed in the paper's Table 2 against our ranking. Usage: python3 -I 5_table2_check.py <code folder> <out>"""
import sys, pandas as pd
T = open(f'{sys.argv[1]}/table2_adjectives.txt').read()
if T.startswith('PASTE HERE'): raise SystemExit("code/table2_adjectives.txt: paste the 100 adjectives of the paper's Table 2 (page 16) first")
T = T.split()
a = pd.read_csv(f'{sys.argv[2]}/adjectives.csv'); a['rank'] = range(1, len(a) + 1); h = a[a.adjective.isin(T)]
s = f'Table 2 words {len(T)}; in our vocabulary {len(h)}; among our 100 most AI-leaning {(h["rank"] <= 100).sum()}; used more by AI in our references {(h.log_odds_ratio > 0).sum()}'
print(s); open(f'{sys.argv[2]}/table2_check.txt', 'w').write(s + '\n')
