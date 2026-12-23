# Share of peer reviews changed by a language model: code written from the paper

Paper: Liang and others, "Monitoring AI-Modified Content at Scale" (ICML 2024, arXiv 2403.07183). This code is not the authors'. It follows the paper's
method on public copies of the reviews, with GPT-4 reviews made by other researchers in place of the authors' own, of which no public copy was found.
Results and limits: [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

## Run
Python 3.11 with pandas 2.2.3, numpy 1.26.4, scipy 1.13.1, nltk 3.9.1, pyarrow 16.1.0, fsspec 2024.12.0, aiohttp 3.11.10. About 10 minutes on
5 cores and 0.5 GB of disk. On a system where Python cannot fork processes (Windows), step 1 does not run as written.

    mkdir -p inputs work out
    python3 -I code/0_download.py inputs
    python3 -I code/1_prepare.py inputs work
    python3 -I code/3_estimate.py inputs work out
    python3 -I code/4_second_check.py inputs work out
    python3 -I code/6_word_presence_check.py inputs out

Two checks need the 100 adjectives of the paper's Table 2 (page 16), pasted in `code/table2_adjectives.txt`:

    python3 -I code/2_vocabulary_check.py inputs work
    python3 -I code/5_table2_check.py code out

## Files
- `code/0_download.py`: every input, at a fixed version except the two NLTK files. No sign-in.
- `code/1_prepare.py`: reviews to sentences to the adjectives of each sentence.
- `code/2_vocabulary_check.py`: which reading of "technical keywords" agrees with the adjectives the paper prints.
- `code/3_estimate.py`: how often each adjective occurs, the validation, Table 7, the main version and six variants.
- `code/4_second_check.py`: the two main numbers again from the same sentences, with other code.
- `code/5_table2_check.py`: our adjectives against Table 2.
- `code/6_word_presence_check.py`: the two main numbers from the raw files, when an adjective counts whatever its tag in the sentence.
- `out/checks.txt`: every comparison with the paper. `out/choices.tsv`, `out/departures.tsv`: choices, and departures from the written plan.
- `out/table7.csv`, `validation.csv`, `variants.csv`, and what each script printed.
- `inputs/SOURCES.tsv`: address, size and checksum of each input.

Step 3 also writes `out/adjectives.csv`, the list of adjectives with their weights. It is left out of the repository because it is drawn from the reviews.

## Inputs (none is stored here)
Reviewers wrote these texts. OpenReview's terms of use release reviews ("comments" there) under CC BY 4.0. The terms below are those that each copy
states, read on 23 December 2026.

| Input | Public copy | Terms stated by the copy |
|---|---|---|
| CoRL 2021 to 2023 and EMNLP 2023 reviews; keywords of ICLR papers | https://huggingface.co/datasets/Samarth0710/reviewbench | CC BY 4.0 |
| ICLR 2018 to 2024 and NeurIPS 2021 to 2023 reviews | https://huggingface.co/datasets/Vidushee/openreview-peer-reviews | none |
| GPT-4 and GPT-3.5 reviews | https://github.com/sandeep82945/AI-Review-Detection (Kumar and others, 2024, arXiv 2410.09770) | none |
| Keywords of ICLR papers | https://huggingface.co/datasets/nhop/OpenReview | CC BY-NC 4.0 |
| Tagger and sentence splitter | https://github.com/nltk/nltk_data | tagger: MIT License; splitter: none stated in the NLTK index |

Where a copy states no terms, whoever runs the code should decide whether their use is allowed.
