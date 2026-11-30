# Changelog

## 0.8.0-prerelease, 2026-11-30

- The six rejected arXiv screening records that the first author judged eligible in her check of a random 50 are added as rows P229 to P234 of `corpus.csv` (234 papers, 217 included, 198 that evaluate a defense). On a full reading 2 of the 6 met the inclusion rule. Their files are in `data/coding/added_from_screening_check/`: the first coding step, the review step and her verification.
- `first_pass_evidence.csv`, `model_release_dates.csv` (two models) and `verification_by_first_author.csv` (5,616 codes) are updated, and `docs/online_resource_1.pdf` is the version of the revised manuscript.
- `results/summary_by_group.csv` and `results/group_differences.csv` were computed again.

## 0.7.0-prerelease, 2026-11-29

- Nine papers that the first author re-included after her second reading of the full-text exclusions (28 Nov 2026) are added as rows P220 to P228 of `corpus.csv` (228 papers, 215 included, 196 that evaluate a defense). Their files are in `data/coding/added_after_exclusion_check/`: her recheck decisions, the first coding step, the review step (not completed for 2608.20413) and her verification.
- `first_pass_evidence.csv`, `model_release_dates.csv` (three models), `verification_by_first_author.csv` (5,472 codes) and `data/screening/verification_of_full_text_exclusions.csv` (her second reading replaces her first judgment of the 10 rechecked records) are updated.
- `results/summary_by_group.csv` and `results/group_differences.csv` were computed again.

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
