# Changelog

## 0.6.0-prerelease, 2026-11-24

- The first author's verification is added: `data/coding/verification_by_first_author.csv` (every field of all 219 papers: decision, proposed code, her code), `data/coding/verification_sample.json`, and her checks of the screening in `data/screening/verification_of_full_text_exclusions.csv` and `verification_of_rejected_screening_records.csv`.
- `corpus.csv` now holds her codes for all papers (206 included, 187 that evaluate a defense).
- `results/summary_by_group.csv` and `results/group_differences.csv` were computed again.

## 0.5.0-prerelease, 2026-11-20

- The review of the proposed codes by a second language model is part of the archive again: `data/coding/second_pass_decisions.csv`, `data/coding/second_pass_changes.csv`, `data/screening/second_pass_eligibility_opinions.csv` and `data/screening/second_pass_screening_check.csv`.
- `corpus.csv` holds the codes after that review (207 included papers, 188 that evaluate a defense). In 0.4.0 it held the codes of the first step alone.
- The two papers that the first author coded by hand were reviewed on 20 November 2026 (48 decisions, one code changed), so all 219 papers went through the review step.
- `results/summary_by_group.csv` and `results/group_differences.csv` were computed again.
- The first author's verification is still in progress. No code is verified by a person.

## 0.4.0-prerelease, 2026-11-18

- First version under version control.
- `corpus.csv` holds, for 219 papers, the codes that a language model proposed under coding guide version 2. The quoted evidence for every code is in `first_pass_evidence.csv`.
- The first author's verification of a random sample of the codes is in progress and will be added as `verification_by_first_author.csv`. Until then no code is verified by a person.
- New script `scripts/compare_groups.py` and result file `results/group_differences.csv`.
