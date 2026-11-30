# An audit of how defenses against jailbreak and prompt injection attacks are evaluated

Data and code for a coded literature audit of evaluation practice in papers that propose or evaluate defenses for large language models (LLMs).

> **Status: pre-release.** The codes in this repository were proposed by one language model, each with a quote from the paper as evidence, reviewed by a second language model, and then verified field by field against the papers by the first author, who saw the proposed codes while verifying. `corpus.csv` holds her verified codes for all 234 papers.

Authors: Abrar Alotaibi, Muhammad Shahid Jabbar, Sadam Al-Azani, Moataz Ahmed (corresponding author).

## What the study does

The study measures how often papers on LLM defenses report the things a reader needs in order to rely on a result: the attacker that is assumed, whether attacks adapt to the defense, the cost to benign use, how attack success is judged and whether that judgment is validated, repeated runs and intervals, the size of the test set, inference cost, the target models, and code release.

Papers were found with one query in arXiv and Scopus on 10 November 2026 and were coded from full text. The paper reports three groups: a high-impact census (H and M below), an arXiv random sample (R) and a Scopus-only random sample (S).

| Group | Definition | Screened | Corpus rows | Coded in this version |
|---|---|---|---|---|
| H, high-impact, 200 or more citations | Every arXiv record with 200 or more citations, plus one journal paper from a supplementary search | 126 | 53 | 53 |
| M, high-impact, 100 to 199 citations | Every arXiv record with 100 to 199 citations. Added on 12 November 2026 | 141 | 59 | 59 |
| R, arXiv random sample | Random sample, drawn by year, of the arXiv records with fewer than 100 citations | 295 | 81 | 81 |
| S, Scopus-only random sample | 160 of the 3,447 Scopus research records that match no arXiv record | 160 | 26 | 26 |

The random sample was drawn as 300 of the 6,445 records with fewer than 200 citations. When the census was extended to 100 citations, the five sampled records with 100 to 199 citations were moved to group M. The sample was not redrawn.

A corpus row is a paper that passed screening and the full-text eligibility check. Some rows are excluded again during coding (`final_inclusion = no`). Run `python scripts/analyze.py` for the counts in this version.

## Repository layout

```
data/
  search/        queries, the 6,571 arXiv records, minimal Scopus identifiers, the search log
  screening/     rubric, both screening passes for every screened record, full-text eligibility checks
  supplementary/ titles from a second index that are not in the arXiv result
  coding/        coding guides (versions 1 and 2), the corpus table, the quoted evidence, model release dates
scripts/         search, citation lookup, Scopus matching, sample draws, analysis
results/         output of scripts/analyze.py
docs/            data dictionary, pipeline description, Scopus query
```

## Main files

| File | Content |
|---|---|
| `docs/online_resource_1.pdf` | Online Resource 1 of the manuscript: search strings, figures and tables moved from the article, the coding guide, and the list of audited papers with their main codes |
| `data/coding/corpus.csv` | One row per paper in the corpus (234 rows) with its group, metadata and the code for each of the 24 fields |
| `data/coding/first_pass_evidence.csv` | For each coded paper and field: the first-pass value, the location in the paper and a verbatim quote of at most 25 words |
| `data/coding/coding_guide_v2.txt` | The decision rule for every field |
| `data/coding/second_pass_decisions.csv` | Every decision of the review step (the second language model) with its written reason; `second_pass_changes.csv` lists only the codes on which the two steps differ |
| `data/coding/verification_by_first_author.csv` | The first author's decision on every proposed code of the papers she verified (added when the verification is finished), with `verification_sample.json`, the random sample |
| `data/coding/hand_coded_pilot.csv` | The two papers that the first author coded by hand, next to the first-pass codes |
| `data/screening/arxiv_screening.csv` | The 562 screened arXiv records with both screening passes |
| `data/screening/scopus_only_sample_screening.csv` | The 160 sampled Scopus-only records with both passes and the outcome |
| `data/search/arxiv_records.json` | All 6,571 records returned by the arXiv search, with group membership |
| `results/summary_by_group.csv` | Counts, shares and Wilson 95% intervals per field and group |
| `results/group_differences.csv` | Differences between the high-impact group and the arXiv random sample, with 95% intervals, over all years and within 2025 |

Column definitions are in [`docs/data_dictionary.md`](docs/data_dictionary.md). The steps of the study are described in [`docs/pipeline.md`](docs/pipeline.md).

## Reproducing

Python 3.9 or later. The analysis and the sample draws use the standard library only.

```
python scripts/draw_samples.py    # redraws both random samples and checks them against the stored samples
python scripts/analyze.py         # writes results/summary_by_group.csv
python scripts/compare_groups.py  # writes results/group_differences.csv
```

`scripts/fetch_arxiv.py` and `scripts/fetch_citations.py` rerun the search and the citation lookup. A new run reflects the day it is run, so its counts will differ from the archived search of 10 November 2026.

## What is not included, and why

- **Full texts and PDFs of the audited papers.** They belong to their authors and publishers. Each paper is identified by its arXiv identifier or DOI.
- **The Scopus export.** Scopus content is licensed. The repository holds only the identifier, year, document type and DOI of each record, and the title and source of the 160 sampled records.
- **Citation counts for all records.** Counts from Semantic Scholar are given for the 562 screened records. For the other records only the resulting group membership is stored.

## How the codes were produced

Language models screened titles and abstracts in two independent passes and checked eligibility from the full text where the passes disagreed. One language model then proposed the code for each of the 24 fields of every paper, with a quote from the paper as evidence (`data/coding/first_pass_evidence.csv`). A second, different language model reviewed every proposed code and accepted or replaced it with a written reason (`data/coding/second_pass_decisions.csv`). `corpus.csv` holds the codes after this review. The first author then verified every code against the paper (`data/coding/verification_by_first_author.csv`); her codes are the ones in `corpus.csv`. Nine papers that had been excluded at the full-text check were re-included by the first author after she read them again, coded with the same two steps and verified by her (`data/coding/added_after_exclusion_check/`). The six rejected screening records that she judged eligible in her check of a random 50 were added in the same way (`data/coding/added_from_screening_check/`). Details are in `docs/pipeline.md`.

## Open items before the first public release

- [x] Verification of the codes by the first author (all 219 papers of the first coding, 21 to 24 November 2026; the 9 papers added after her check of the exclusions, 28 and 29 November 2026)
- [ ] Confirm the model identifier of the first coding step from the session logs (see the note at the end of `docs/pipeline.md`)
- [ ] The exact Scopus query string as logged by Scopus, if it can still be found. `docs/scopus_query.md` holds a reconstruction and a check of it against the export
- [ ] Mark which of the 54 references in `data/screening/known_papers_check.csv` are the 42 in-scope ones
- [ ] Confirm the licenses below and the terms for sharing Scopus identifiers and Semantic Scholar counts
- [ ] Archive the release with a DOI and add it to `CITATION.cff`

## License

Code in `scripts/` is under the MIT License (`LICENSE`). The data produced by the study (screening decisions, codes, coding guides, results) is under Creative Commons Attribution 4.0 (`LICENSE-DATA.md`). arXiv metadata is provided by arXiv under CC0. Quotes in the evidence file remain the work of the cited authors and are reproduced for the purpose of scholarly review.

## Citation

A citation entry will be added when the paper is public. Until then, see `CITATION.cff`.

## Contact

Corresponding author: Moataz Ahmed.
