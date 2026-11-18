# Search log

Copied from the study workbook. One entry per step, in the order the steps were carried out.

## Source

arXiv API (export.arxiv.org/api/query), title and abstract fields

## Run time (UTC)

2026-11-10T18:28:48.367673+00:00

## Date window

First submission from 1 January 2022 to 10 November 2026

## Query

((ti:jailbreak OR abs:jailbreak OR ti:jailbreaks OR abs:jailbreaks OR ti:jailbreaking OR abs:jailbreaking OR ti:jailbroken OR abs:jailbroken OR ti:"prompt injection" OR abs:"prompt injection" OR ti:"prompt injections" OR abs:"prompt injections" OR ti:"indirect prompt injection" OR abs:"indirect prompt injection") OR (((ti:guardrail OR abs:guardrail OR ti:guardrails OR abs:guardrails OR ti:safeguard OR abs:safeguard OR ti:safeguards OR abs:safeguards OR ti:"safety classifier" OR abs:"safety classifier" OR ti:"guard model" OR abs:"guard model" OR ti:"safety filter" OR abs:"safety filter" OR ti:"content moderation" OR abs:"content moderation") OR (ti:"malicious instructions" OR abs:"malicious instructions" OR ti:"harmful instructions" OR abs:"harmful instructions" OR ti:"harmful content" OR abs:"harmful content" OR ti:"harmful queries" OR abs:"harmful queries" OR ti:"harmful requests" OR abs:"harmful requests" OR ti:"harmful behaviors" OR abs:"harmful behaviors" OR ti:"harmful outputs" OR abs:"harmful outputs" OR ti:"harmful responses" OR abs:"harmful responses" OR ti:"red teaming" OR abs:"red teaming" OR ti:red-teaming OR abs:red-teaming OR ti:over-refusal OR abs:over-refusal OR ti:"safety alignment" OR abs:"safety alignment" OR ti:"adversarial prompts" OR abs:"adversarial prompts" OR ti:"safety detector" OR abs:"safety detector" OR ti:"unsafe content" OR abs:"unsafe content")) AND (ti:LLM OR abs:LLM OR ti:LLMs OR abs:LLMs OR ti:"language model" OR abs:"language model" OR ti:"language models" OR abs:"language models"))) AND submittedDate:[202201010000 TO 202611102359]

## Records returned

6571

## Unique records after removing versions

6571

## Records by year of first submission

2022: 10, 2023: 259, 2024: 1051, 2025: 2090, 2026: 3161

## Sensitivity check

41 of 42 known defense papers and benchmarks were retrieved (file search_2026-11-10/sensitivity_check.json; that file lists 54 references of the earlier manuscript, including borderline and out-of-scope ones, of which 47 were retrieved)

## Citation data

Semantic Scholar batch API, 10 November 2026. Matched 6521 of 6571. Unmatched records were treated as below the threshold.

## High-impact stratum (H)

All records with 200 or more citations: 126 records, all screened

## Random stratum (R)

300 records drawn at random from the other 6,445, allocated in proportion to year (2023: 9, 2024: 47, 2025: 97, 2026: 147). Python random.Random seed 20261110.

## Screening

Title and abstract, two independent AI passes with one written rubric. Agreement on the five roles: 400 of 426 (93.9%), Cohen's kappa 0.885.

## Not searched

Scopus, IEEE Xplore, ACM Digital Library, Google Scholar. Papers that are not on arXiv are not in the frame.

## Supplementary source 1: Lacuna Research

ML and AI paper index, queried through its connector on 10 November 2026. Title-field searches for jailbreak (354), jailbreaking (209), jailbreaks (77), guardrail (52), guardrails (77), and the first 300 results for prompt injection, same date window. 910 unique titles after filtering and removing duplicates.

## Overlap with the arXiv frame

839 of 910 (92.2%) are in the arXiv frame: 827 by arXiv number or title, 12 more under a different title. 71 (7.8%) are not in the frame: 41 not eligible by title, 25 candidates, 5 borderline. Classification of the 71 is by title only.

## Supplementary source 2: SciSpace

Four natural-language searches limited to papers with 200 or more citations returned only 8 results, all already in the arXiv frame. Too few to count as a completeness check.

## Elicit

Could not be used: the account plan has no API access.

## Added to the high-impact group

One paper found through Lacuna is not on arXiv and has 542 citations on Semantic Scholar (checked 10 November 2026): Defending ChatGPT against jailbreak attack via self-reminders, Nature Machine Intelligence 2023, doi 10.1038/s42256-023-00765-8.

## Full texts

PDF and plain text for 156 of the 157 eligible or undecided arXiv records are in paper_C/papers. arXiv 2412.15267 was withdrawn by its authors and is dropped.

## Second database: Scopus

Advanced search through the KFUPM library subscription on 10 November 2026. Same terms as the arXiv query in TITLE-ABS-KEY, PUBYEAR 2022 to 2026. 5,340 documents (3,350 conference papers, 1,428 articles, 239 reviews, 135 conference reviews, 111 book chapters, 77 other). Export: scopus_export.csv.

## Overlap with arXiv

1,723 Scopus records match the arXiv result by DOI or title (1,718 distinct arXiv records). 3,617 Scopus records do not match. Title matching is conservative, so some unmatched records are arXiv papers published under a changed title.

## Scopus-only frame and sample

3,447 unmatched records of research document types. A random sample of 160 was drawn at the same sampling fraction as the arXiv random group (300 of 6,445), in proportion to year, seed 20261111.

## Screening of the Scopus-only sample

Same rubric, two independent AI passes: agreement 154 of 160, kappa 0.89. 24 eligible by both passes (17 defense, 2 defense evaluation, 5 benchmark), 10 undecided, 126 not eligible. At least one of the 24 is an arXiv paper under another title.

## Known relevant papers in Scopus

Of the 47 known papers found on arXiv, 27 are also in the Scopus result. Scopus alone would miss many preprints and some venues.

## Scopus-only group: full texts

Of 33 records needing full text (24 eligible and 10 undecided, minus one duplicate of an arXiv-frame paper), 29 were obtained: 9 open access and 20 through the KFUPM library. 4 were not available (two Springer items, one SPIE paper, one British Journal of Anaesthesia article).

## Scopus-only group: outcome

Full-text check of 7 undecided records: 3 eligible, 4 not eligible. 25 papers coded under guide version 2: 24 included, 23 of which evaluate a defense.

## Paper added to the high-impact group: full text

11 November 2026. KFUPM has no subscription to Nature Machine Intelligence. The published article was downloaded from the first author's website (https://xyq7.github.io/papers/NMI-JailbreakDefense.pdf, publisher PDF, 16 pages) and the supplementary information from the publisher (open). Both were coded under guide version 2. The Research Square preprint (version 1, June 2023) was coded first and is kept for reference; the published version has four target models where the preprint has one.

## Scopus-only group: second attempt at the four missing full texts

11 November 2026. Web searches found no open copy of S10, S13 or S33, and the JCST site shows S19 only in a viewer. With the KFUPM library sign-in active, all four publisher pages still offered only purchase (Springer for S13 and S19, SPIE for S33, ScienceDirect for S10). KFUPM does not subscribe to them. All four remain not obtained.

## Scopus-only group: the four papers without full text

11 November 2026. Decided on the abstract. S10 and S19: not eligible. S13 and S33: eligible, full text not retrieved, not coded. The group therefore has 26 eligible papers, of which 24 are coded and included and 2 could not be retrieved. S30 was coded and excluded.

## Scopus-only group: final status

12 November 2026. S13 was bought from Springer and coded: included, evaluates a defense. The interlibrary loan request for S33 was not filled and the purchase on the SPIE site failed, so S33 stays not retrieved. Final: 26 papers coded, 25 included, 24 of which evaluate a defense; 1 eligible paper not retrieved.

## Census extended to 100 or more citations (group M)

12 November 2026. The arXiv result holds 141 records with 100 to 199 Semantic Scholar citations (counts of 10 November 2026). Five of them were already in the random sample (two eligible and coded, three not eligible). The other 136 were screened with the same rubric by the same two models: agreement 130 of 136, Cohen's kappa 0.923; 51 eligible by both, 8 undecided, 77 not eligible.

## Group M: full texts and coding

12 November 2026. PDFs of the 59 eligible and undecided records were downloaded from arXiv on 12 November 2026 (latest version on that day). Full-text check of the 8 undecided: 6 eligible, 2 not eligible. 57 papers coded under guide version 2: 53 included, 4 excluded, 48 evaluate a defense. With the two papers moved from the random sample, group M has 59 coded papers, 55 included.

## Random sample after the extension

The random group now describes arXiv records with fewer than 100 citations: 295 of the 300 sampled records, from 6,304 such records. The sample was not redrawn.

