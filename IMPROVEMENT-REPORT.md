# Improvement report: AI-modified content in AI conference peer reviews

| | |
|---|---|
| Study | Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews |
| Authors | Weixin Liang, Zachary Izzo, Yaohui Zhang, Haley Lepp, Hancheng Cao, Xuandong Zhao, Lingjiao Chen, Haotian Ye, Sheng Liu, Zhi Huang, Daniel A. McFarland, James Y. Zou, 2024 |
| Version used | arXiv version 4, May 2026: https://arxiv.org/abs/2403.07183 (same main table as the ICML 2024 edition). Page numbers are those of this file |
| Census score before | 2 of 6: method described in detail; the repository that the paper names holds the files of a later paper and none of this one |
| Census score after | 4 of 6: the whole chain runs and the main output does not match; marks "our code; stand-in data" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6: one agent for the plan, code and checks, another for the second check, under the census project's improvement protocol |
| Cost | 5.48 dollars at API list prices: 3.42 for the searches, the code and its checks and 2.06 for the second check and this repository |

## 1. Summary
No code or data of this paper was found. This work adds code for every step, from the reviews to the share of text changed by a language model, and
runs it on public copies of the reviews and on GPT-4 reviews made by other researchers. It gives 4.0 percent for CoRL 2023 and 8.1 percent for
EMNLP 2023, against 6.5 and 16.9 in the paper. The numbers do not match. On mixes with a known share, the code is also less accurate than the
paper's: it exceeds the paper's limit of 2.4 points for two conferences of three. The direction and the order of the conferences agree.

## 2. What the authors published
The paper names a repository, Mapping-the-Increasing-Use-of-LLMs-in-Scientific-Papers. It holds the files of a later paper, on scientific abstracts,
and none of this one: no review, no word list for reviews, none of the values. Under the census rules, the files of a later paper do not count for the score.

Other places searched on 23 December 2026: the first author's other GitHub repositories, GitHub by title and method, DataCite (which covers Harvard
Dataverse, openICPSR, Zenodo and Dryad), and Hugging Face under two guessed account names. Nothing was found. OSF refuses scripts and was not asked.
The paper's OpenReview page is behind a browser check, so a supplement there cannot be ruled out.

## 3. What was improved
- **Code** (`code/`): reviews to sentences to adjectives; how often each adjective appears in human and in GPT-4 sentences; the share by maximum
  likelihood (equations 1 to 3, pages 4 and 5); the paper's validation on mixes with a known share.
- **Reviews**: public copies on Hugging Face. OpenReview answers scripts with a browser check, so nothing was collected there.
- **GPT-4 reviews, a stand-in**: 760 reviews of ICLR 2022 papers from Kumar and others (2024), in place of the authors' own. Their repository has two
  sets. The one used is the set they call "regenerated", because its files name the model.
- **Taken from the repository the paper names**: one setting, the smallest number of sentences a word must appear in (5 human, 3 AI). None of its
  files is run, copied or needed.

## 4. How it was checked
- **Main numbers: both miss.** The rule was a gap of at most 4 percent at both ends. The choices and the two deciding numbers were written down before the
  first share was computed.

| | Ours | Paper (Table 7, page 21) |
|---|---|---|
| CoRL 2023 | 3.98 (plus or minus 0.46) | 6.5 (plus or minus 0.7) |
| EMNLP 2023 | 8.12 (plus or minus 0.29) | 16.9 (plus or minus 0.5) |

- **Validation on known shares: two of three fail.** The largest errors, in points, for shares of 0 to 25 percent. The paper gives 2.4 as its limit.

| | Ours | Paper (Table 5, page 20) | Within 2.4 |
|---|---|---|---|
| ICLR 2023 | 1.5 | 1.7 | yes |
| NeurIPS 2022 | 2.9 | 1.9 | no |
| CoRL 2022 | 3.3 | 2.4 | no |

  In these mixes ours comes out too high at every share. So the check does not show why the main numbers come out lower than the paper's.
- **Second calculation**: other code on the same sentences gives the same two values, 3.98 and 8.12.
- **Six variants fixed before the run** (vocabulary and GPT reviews): 1.9 to 4.7 for CoRL, 4.9 to 10.8 for EMNLP. All miss.
- **One more reading, tried by the second check after the run**: an adjective counts whenever the word is in the sentence, not only where it is tagged as an
  adjective. It gives 4.85 and 9.65. Both miss, and the main numbers stay as they were.
- **Review counts** (Table 1, page 6): CoRL equal in all three years (558, 756, 759); EMNLP 6,413 against 6,419. ICLR 2018 to 2022, the human reference, has
  5 to 22 percent fewer reviews than the paper.
- **The other seven rows of Table 7 that were computed**: none within 4 percent. NeurIPS, ICLR and CoRL each rise after ChatGPT, and the four later
  conferences keep the paper's order.
- **Adjectives** (Table 2, page 16): 52 of the 100 the paper prints are in the vocabulary, all used more by GPT-4; 21 are among the 100 most AI-leaning here.
- **Repeat runs**: the chain was run again from newly downloaded files, and once more by the second check. The outputs were identical.
- **The paper's tables**: Table 18 (page 32, a model trained on whole documents) and Table 30 (page 39, a model trained on GPT-3.5 reviews) print the same
  numbers. Table 30 is the one to compare with our GPT-3.5 variant.

## 5. What it does not do
It does not show that the paper's numbers are wrong, and it does not say what causes the gap. The known differences are:

- the GPT-4 reviews: other prompts, other papers, and a GPT-4 version that their makers do not state (the paper used gpt-4-0613);
- the human reference, which has fewer reviews than the paper's;
- the tagger, the sentence splitter and the smallest counts, which the paper does not print;
- the characters deleted from the human sentences to match the public GPT-4 reviews.

The share of the gap that comes from each was not measured. The work does not cover NeurIPS 2019 and 2020, the Nature journals, the results on deadlines,
citations, replies and confidence, or the proofreading test.

## 6. Choices the paper does not state
Ten choices are in `out/choices.tsv`, with the place in the paper. Those that matter most:

- The tagger that finds adjectives (NLTK). A word counts only where it is tagged as an adjective.
- Technical keywords are read as keywords of one word. The wider reading would remove 7 of the 100 adjectives the paper prints.
- An adjective must appear in both references, with the smallest counts given in section 3.
- The public GPT-4 reviews had lost their hyphens, commas and question marks. The same characters are deleted from the human sentences.

The departures from the written plan are in `out/departures.tsv`. None changes a main number.

## 7. How to get the data
`code/0_download.py` fetches everything, with no sign-in. `improved/README.md` lists each source and the terms it states. Two sources of reviews state none: the copy
of the ICLR and NeurIPS reviews, and the GPT-4 reviews. The reviews were written by people, so the repository holds no review text, no file per review and no
word list drawn from them. No public copy of the authors' GPT-4 reviews was found. Making them again needs paid calls to gpt-4-0613, a model version that may
no longer be served.

## 8. How to run it
Python 3.11 and seven packages, listed with their versions in `improved/README.md`. About 10 minutes. From the folder `improved/`:

```
mkdir -p inputs work out
python3 -I code/0_download.py inputs
python3 -I code/1_prepare.py inputs work
python3 -I code/3_estimate.py inputs work out
python3 -I code/4_second_check.py inputs work out
python3 -I code/6_word_presence_check.py inputs out
```

Steps 2 and 5 also need the adjectives of the paper's Table 2, pasted in `code/table2_adjectives.txt`:

```
python3 -I code/2_vocabulary_check.py inputs work
python3 -I code/5_table2_check.py code out
```

## 9. Files
- The authors' materials are not here: section 2 says what the paper names.
- `improved/`: `code/` (seven scripts and one placeholder), `out/` (results, checks, choices, departures), `inputs/SOURCES.tsv` (addresses and checksums),
  `README.md`.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 4 of 6, does not change.
