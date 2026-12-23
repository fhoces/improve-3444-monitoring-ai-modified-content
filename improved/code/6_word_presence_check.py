"""Step 6, added by the second check, after the result was known. The two main numbers with other code from the raw files on, and with another
reading of the paper: an adjective of the vocabulary counts whenever the word is in the sentence, whatever its tag there. In step 1 it counts
only where the tagger marks it as an adjective. The words are those of step 3; shares, sentences and alpha are computed again here.
Usage: python3 -I 6_word_presence_check.py <inputs> <out>   (needs adjectives.csv, written by step 3)"""
import json, re, sys
import numpy as np, pandas as pd, nltk
I, OUT = sys.argv[1:3]
adj = pd.read_csv(f'{OUT}/adjectives.csv').adjective.tolist(); ix = {w: i for i, w in enumerate(adj)}
nltk.data.path[:] = [I + '/nltk']; P = nltk.tokenize.PunktTokenizer('english')
F = {y: ['review'] for y in range(2018, 2022)} | {2022: ['summary_of_the_paper', 'main_review', 'summary_of_the_review']}
LOST = re.compile(r"[-,?!*/;'$%&#@+=<>{}|~^]")          # characters absent from the public GPT-4 reviews

def sentences(text):
    for line in text.split('\n'):
        for s in P.tokenize(line.strip()):
            w = re.findall(r"[^\W\d_]+", LOST.sub('', s).lower())
            if len(w) >= 2: yield {ix[t] for t in w if t in ix}
def human(y):
    d = pd.read_csv(f'{I}/vidushee/iclr_{y}_reviews.csv', low_memory=False)[F[y]].fillna('').astype(str)
    return [s for r in d.values for x in r for s in sentences(x)]
def target(v, fields):
    t = pd.read_parquet(f'{I}/reviewbench/{v}.parquet'); t = t[t.year == 2023]
    return [s for r in t.reviews_json for x in json.loads(r) for k in fields for s in sentences(str(x.get(k) or ''))]
def count(S):
    c = np.zeros(len(adj))
    for s in S:
        for i in s: c[i] += 1
    return c, len(S)

h, nh = np.zeros(len(adj)), 0
for y in F: c, n = count(human(y)); h += c; nh += n
a, na = count([s for v in json.load(open(f'{I}/kumar/regen_gpt4_iclr.json')).values() for s in sentences(re.sub(r'\s{2,}', '\n', v))])
p, q = h / nh, a / na
lor = np.log(q / (1 - q)) - np.log(p / (1 - p)); base = (np.log1p(-q) - np.log1p(-p)).sum()
out = [f'adjectives {len(adj)}']
for v, f in [('corl', ['summary_of_paper', 'review_text', 'summary_of_recommendation', 'questions_for_rebuttal']),
             ('emnlp', ['paper_topic_and_main_contributions', 'reasons_to_accept', 'reasons_to_reject', 'questions_to_authors'])]:
    r = np.exp(np.array([base + sum(lor[i] for i in s) for s in target(v, f)])); al = .1
    for _ in range(4000): al = np.mean(al * r / (al * r + 1 - al))       # expectation-maximisation
    out.append(f'{v}_2023 {100 * al:.2f}')
print('\n'.join(out)); open(f'{OUT}/word_presence_check.txt', 'w').write('\n'.join(out) + '\n')
