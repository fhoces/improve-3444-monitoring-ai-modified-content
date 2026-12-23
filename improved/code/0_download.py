"""Step 0. Fetch every input from its public copy, at a fixed version (the two NLTK files: the current one). Needs about 0.5 GB of disk.
Usage: python3 -I 0_download.py <inputs folder>. No sign-in. Writes SOURCES.tsv (file, address, date, bytes, sha256)."""
import sys, os, zipfile, hashlib, datetime, urllib.request
import pandas as pd, pyarrow.parquet as pq, fsspec
IN = sys.argv[1]; HF = 'https://huggingface.co/datasets/'
V = HF + 'Vidushee/openreview-peer-reviews/resolve/5f75f3464d5080ef8f3d6144aacba86d24f849b7/data/'
B = HF + 'Samarth0710/reviewbench/resolve/7d1b399bd7297318a2d6284b5349326166702530/data/'
N = HF + 'nhop/OpenReview/resolve/751904d52705081496227083a41902bf44280ef9/data/'
K = 'https://raw.githubusercontent.com/sandeep82945/AI-Review-Detection/fc7b7d479f5dd241da39eaede8c3b53a0c641605/Dataset/Regenerated%20Dataset/'
L = 'https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/'
rows = []
def note(path, url):
    b = open(f'{IN}/{path}', 'rb').read()
    rows.append((path, url, datetime.date.today().isoformat(), len(b), hashlib.sha256(b).hexdigest()))
def get(url, path):
    os.makedirs(os.path.dirname(f'{IN}/{path}'), exist_ok=True); urllib.request.urlretrieve(url, f'{IN}/{path}'); note(path, url)
def columns(url, cols):          # reads only these columns; the paper texts in the same files are not downloaded
    with fsspec.open(url, block_size=2**20) as f: return pq.ParquetFile(f).read(columns=cols).to_pandas()

for y in ['iclr_2018', 'iclr_2019', 'iclr_2020', 'iclr_2021', 'iclr_2022', 'iclr_2023', 'iclr_2024', 'neurips_2021', 'neurips_2022', 'neurips_2023']:
    get(f'{V}{y}_reviews.csv', f'vidushee/{y}_reviews.csv')
for a, b in [('gpt-4/gpt4_regenerated_iclr', 'regen_gpt4_iclr'), ('gpt-4/gpt4_regenerated_neur', 'regen_gpt4_neur'), ('gpt-3.5/gpt3.5_regenerated_iclr', 'regen_gpt3.5_iclr')]:
    get(f'{K}{a}.json', f'kumar/{b}.json')
for a in ['taggers/averaged_perceptron_tagger_eng', 'tokenizers/punkt_tab']:
    get(f'{L}{a}.zip', f'nltk/{a}.zip'); zipfile.ZipFile(f'{IN}/nltk/{a}.zip').extractall(f'{IN}/nltk/{os.path.dirname(a)}')
os.makedirs(f'{IN}/reviewbench', exist_ok=True)
for v in ['corl', 'emnlp']:
    u = f'{B}{v}-00000-of-00001.parquet'
    columns(u, ['forum_id', 'year', 'venue_id', 'reviews_json']).to_parquet(f'{IN}/reviewbench/{v}.parquet'); note(f'reviewbench/{v}.parquet', u + ' (columns)')
ks = [columns(f'{B}iclr-0000{i}-of-00005.parquet', ['venue_id', 'keywords']) for i in range(5)]
for i in range(6):
    t = columns(f'{N}train-0000{i}-of-00006.parquet', ['venue', 'field_of_study'])
    ks.append(t[t.venue.str.match(r'ICLR_cc_20\d\d_Conference', na=False)].rename(columns={'venue': 'venue_id', 'field_of_study': 'keywords'}))
pd.concat(ks).to_parquet(f'{IN}/keywords.parquet'); note('keywords.parquet', 'keyword columns of the ICLR files of the two Hugging Face collections above')
pd.DataFrame(rows, columns=['file', 'address', 'date', 'bytes', 'sha256']).to_csv(f'{IN}/SOURCES.tsv', sep='\t', index=False)
