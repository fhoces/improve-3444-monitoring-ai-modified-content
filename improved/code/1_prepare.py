"""Step 1. Reviews to sentences to the set of adjectives in each sentence.
Usage: python3 -I 1_prepare.py <inputs folder> <work folder>
Writes one parquet per corpus: review (index), n_words, adj (space-joined adjectives of the sentence)."""
import sys, re, json, multiprocessing as mp
import pandas as pd, nltk
IN, WORK = sys.argv[1], sys.argv[2]
nltk.data.path[:] = [IN + '/nltk']

FIELDS = {  # the free-text parts of each review form
 'iclr_2018': ['review'], 'iclr_2019': ['review'], 'iclr_2020': ['review'], 'iclr_2021': ['review'],
 'iclr_2022': ['summary_of_the_paper', 'main_review', 'summary_of_the_review'],
 'iclr_2023': ['summary_of_the_paper', 'strength_and_weaknesses', 'clarity,_quality,_novelty_and_reproducibility', 'summary_of_the_review'],
 'iclr_2024': ['summary', 'strengths', 'weaknesses', 'questions'],
 'neurips_2021': ['summary', 'main_review', 'limitations_and_societal_impact'],
 'neurips_2022': ['summary', 'strengths_and_weaknesses', 'questions', 'limitations'],
 'neurips_2023': ['summary', 'strengths', 'weaknesses', 'questions', 'limitations'],
 'corl_2021': ['summary', 'strengths_and_weaknesses', 'summary_of_recommendation'],
 'corl_2022': ['summary', 'strengths_and_weaknesses', 'summary_of_recommendation'],
 'corl_2023': ['summary_of_paper', 'review_text', 'summary_of_recommendation', 'questions_for_rebuttal'],
 'emnlp_2023': ['paper_topic_and_main_contributions', 'reasons_to_accept', 'reasons_to_reject', 'questions_to_authors'],
}
# characters absent from the public GPT-4 reviews (their collectors deleted them, joining hyphenated words);
# the same deletion is applied to human sentences, after they are split, so that a word is written one way on both sides
KEEP = re.compile("[^\\w\\s.:()\"\u2019\u201c\u201d\u2018\u2014\u2013\\\\\\[\\]`]")

def reviews(name):
    if name.startswith('gpt'):
        j = json.load(open(f'{IN}/kumar/{ {"gpt4_iclr":"regen_gpt4_iclr","gpt4_neurips":"regen_gpt4_neur","gpt35_iclr":"regen_gpt3.5_iclr"}[name]}.json'))
        # line breaks were lost there; a run of two or more spaces marks a former list item, question mark or line break
        return [[re.sub(r'\s{2,}', '\n', v)] for v in j.values()]
    v, y = name.split('_')
    if v in ('corl', 'emnlp'):
        t = pd.read_parquet(f'{IN}/reviewbench/{v}.parquet'); t = t[t.year == int(y)]
        return [[str(x.get(f) or '') for f in FIELDS[name]] for r in t.reviews_json for x in json.loads(r)]
    d = pd.read_csv(f'{IN}/vidushee/{name}_reviews.csv', low_memory=False)[FIELDS[name]].fillna('')
    return d.astype(str).values.tolist()

_p = _w = None
def init():
    global _p, _w
    _p = nltk.tokenize.PunktTokenizer('english')
    _w = nltk.tokenize.NLTKWordTokenizer()

def one(a):
    i, parts = a; out = []
    for part in parts:
        for line in part.split('\n'):
            for s in _p.tokenize(line.strip()):
                tok = _w.tokenize(KEEP.sub('', s))
                n = sum(any(c.isalpha() for c in t) for t in tok)
                if n < 2: continue                      # paper: sentences with 2 or more words
                adj = {t.lower().strip('.') for t, g in nltk.pos_tag(tok) if g in ('JJ', 'JJR', 'JJS')}
                out.append((i, n, ' '.join(sorted(t for t in adj if t.isalpha() and len(t) > 1))))
    return out

if __name__ == '__main__':
    mp.set_start_method('fork')
    names = list(FIELDS) + ['gpt4_iclr', 'gpt4_neurips', 'gpt35_iclr']
    with mp.Pool(5, init) as pool:
        for n in names:
            r = reviews(n)
            rows = [x for o in pool.imap(one, enumerate(r), chunksize=50) for x in o]
            d = pd.DataFrame(rows, columns=['review', 'n_words', 'adj']); d.to_parquet(f'{WORK}/{n}.parquet')
            print(n, 'reviews', len(r), 'sentences', len(d), 'per review', round(len(d)/len(r), 2), flush=True)
