# Improvement of "Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews" (Liang and others)

ICML 2024; arXiv 2403.07183, version 4 of May 2026.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper by
the census project, for every step from the peer reviews to the share of their text that a language model changed. It runs on public copies of the
reviews, with GPT-4 reviews made by other researchers in place of the authors' own. **The result does not match the paper**: 3.98 percent against 6.5
for CoRL 2023 and 8.12 against 16.9 for EMNLP 2023.

Everything is in `improved/`. The repository holds code, totals and checks. It holds no review, no sentence or file per review, no word list and none
of the authors' materials.

## Where to get the original materials

- **The paper**: https://arxiv.org/abs/2403.07183. No code or data for it was found. Section 2 of the report lists the places searched.
- **The repository named in the paper**: https://github.com/Weixin-Liang/Mapping-the-Increasing-Use-of-LLMs-in-Scientific-Papers. It belongs to a
  later paper on scientific abstracts. One setting was taken from it (section 3 of the report).
- **The reviews and the GPT-4 reviews**: public copies made by others. Addresses and terms are in `improved/README.md`.

## Running

From `improved/`: the commands are in `improved/README.md`. No sign-in, about 10 minutes and 0.5 GB of disk.
