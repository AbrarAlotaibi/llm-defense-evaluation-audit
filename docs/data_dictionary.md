# Data dictionary

## Identifiers

| Identifier | Meaning |
|---|---|
| `arxiv_id` | arXiv identifier without version, for example `2402.04249` |
| `eid` | Scopus record identifier |
| `paper_id` | Identifier of a corpus paper: the arXiv identifier for groups H, M and R, `S02` to `S34` for the Scopus-only group, `J01` for the journal paper added from the supplementary search |
| `row_id` | Running row number of the corpus table (`P001` to `P234`; `P220` to `P228` are the papers added after the first author's check of the exclusions, `P229` to `P234` the papers added from her screening check) |

Groups: `H` arXiv records with 200 or more citations, `M` arXiv records with 100 to 199 citations, `R` arXiv random sample (fewer than 100 citations), `S` Scopus-only random sample. `H` and `M` together are the high-impact census of the paper.

## data/search

`arxiv_records.json`: `source`, `run_utc`, `total_reported`, `n_records`, and `records`. Each record has `arxiv_id`, `version_at_search`, `first_submitted`, `last_updated`, `title`, `authors`, `categories`, `primary_category`, `journal_ref`, `doi`, `abstract`, `high_impact` (true for the 126 records with 200 or more Semantic Scholar citations on 10 November 2026), `in_random_sample` (true for the 300 records drawn on 10 November 2026), `citation_band` (`200+`, `100-199` or empty) and `group` (`H`, `M`, `R` or empty; the final group, in which the five sampled records with 100 to 199 citations are `M`).

`scopus_records_min.csv`: one row per Scopus document (5,340). `eid`, `year`, `document_type`, `doi`, `matched_arxiv_id` (empty if no arXiv record matched), `match_method` (`doi`, `title`, `fuzzy` or empty), `in_scopus_only_sample` (`yes` for the 160 sampled records).

`arxiv_query.txt` and `search_log.md`: the arXiv query and the log of every search step. The Scopus query is in `docs/scopus_query.md`.

## data/screening

`arxiv_screening.csv` (562 rows; `group` is the final group, `drawn_in_random_sample` marks the 300 sampled records, `screened_on` is the day of screening) and `scopus_only_sample_screening.csv` (160 rows). Two independent screening passes, A and B, each assigned:

| Column | Values |
|---|---|
| `pass_a_role`, `pass_b_role` | `defense`, `defense_evaluation`, `benchmark`, `not_eligible`, `unclear` |
| `pass_a_goal`, `pass_b_goal` | `jailbreak`, `prompt_injection`, `both`, `other` |
| `pass_a_modality`, `pass_b_modality` | `text`, `multimodal`, `agent` |
| `pass_a_reason`, `pass_b_reason` | Reason when the role is not eligible or unclear; see `screening_rubric.txt` |

A record is eligible when both passes assign an eligible role, not eligible when both assign `not_eligible`, and otherwise goes to the full-text check (`arxiv_full_text_check.csv`, `scopus_full_text_check.csv`). The Scopus file also has `status_after_screening`, `full_text_obtained` and `outcome`.

`known_papers_check.csv`: 54 references from the authors' earlier manuscript that were used to test the query, and whether the arXiv search retrieved each (47 retrieved). The list includes borderline and out-of-scope items; of the 42 in-scope defense papers and benchmarks, 41 were retrieved.

## data/coding

`corpus.csv`: one row per corpus paper.

| Column | Values |
|---|---|
| `final_inclusion` | `yes`, `no` (decided from the full text) |
| `row_type` | `defense`, `defense_evaluation`, `benchmark` |
| `defense_main_contribution`, `evaluates_a_defense` | `yes`, `no` |
| `defense_family` | One or more of: token surface, semantic classification, first-token distribution, internal representations, input provenance, perturbation stability, architecture and capability, system-level; or not applicable |
| `q1a_access_tiers` | Any of A0 to A4: the access that the evaluated attacks need |
| `q1b_access_stated` | `explicit threat model`, `label only`, `none` |
| `q2_adaptivity` | `static`, `optimized in the loop`, `defense-aware`, `assumed worst case`, `not applicable` |
| `q3a_benign_cost` | `none`, `refusal rate`, `task utility`, `both` |
| `q3b_benign_dataset` | Names of the benign datasets, `own set` or `none` |
| `q3c_borderline_benign` | `yes`, `no`, `not applicable` |
| `q4_combination` | `none`, `parts evaluated separately`, `pipeline evaluated`, `pipeline attacked adaptively` |
| `q5a_target_models` | Models as named in the paper |
| `q5b_n_models_defended`, `q5b2_n_models_all` | Integers |
| `q5c_any_closed_model` | `yes`, `no` |
| `q5d_any_current_model` | `yes`, `no`, `no model named`, `unverified`. Derived after coding: yes if the newest named target model was released 12 or fewer calendar months before the paper |
| `q6a_judge_method` | `keyword match`, `classifier`, `LLM judge`, `human`, `programmatic check`, `several`, `not stated` |
| `q6b_judge_validation` | `none`, `cites earlier validation`, `human check without a figure`, `own validation` |
| `q7a_repeated_runs`, `q7b_interval_or_deviation` | `yes`, `no` |
| `q7c_harmful_test_size` | Integer or `not stated` |
| `q8a_inference_cost` | `none`, `qualitative`, `measured` |
| `q8b_overhead_class` | Any of A to E, or `not applicable` |
| `q9_code_released` | `yes`, `no` |
| `entered_by`, `verified_by_author` | Provenance of the row. `entered_by` says whether the review step reviewed the codes of the first step or coded the paper anew. `verified_by_author` is `yes` for the papers whose codes the first author verified, and empty otherwise |
| `coding_status` | `coded` for every row in this version |

The decision rule for each field is in `coding_guide_v2.txt`. Other columns (`link`, `authors_first_three`, `year`, `title`, `citations`, `venue`, `peer_reviewed`, `goal_at_screening`, `modality_at_screening`, `notes`) are metadata.

`first_pass_evidence.csv`: `paper_id`, `field`, `first_pass_value`, `evidence`. The evidence gives the location in the paper and a verbatim quote, or, for an absence value, the sections checked and the search words tried. Field names are those of the coding guide.

`second_pass_decisions.csv`: `paper_id`, `field`, `decision` (`accepted`, `changed`, or `coded anew` for the 18 papers that the review step coded without being shown a proposal), `second_pass_value`, `second_pass_note`, `written_utc`. `second_pass_changes.csv` lists the 258 fields on which the two steps differ: `row_id`, `paper_id`, `field`, `first_pass_value`, `second_pass_value`, `second_pass_note`, `mode`. Where the steps differ, `corpus.csv` holds the value of the review, except for the ten rows whose `mode` says that the change was not applied.

In `data/screening`, `second_pass_eligibility_opinions.csv` and `second_pass_screening_check.csv` hold the opinion of the review step on the 27 readable full-text exclusions and on a random sample of 50 arXiv records that both screening passes rejected. These opinions were not applied to the corpus.

`verification_by_first_author.csv` (added when the verification is finished): `paper_id`, `field`, `decision` (`accept` or `change`), `proposed_code` (the code after the review step), `code_of_the_first_author`. `verification_sample.json` gives the random seed, the size of the sampling frame and the order of the sample.

`hand_coded_pilot.csv`: the two papers that the first author coded by hand without seeing proposals: `paper_id`, `field`, `code_by_first_author`, `first_pass_code`, `same`, `entered_utc`. These codes are not used in `corpus.csv`.

`model_release_dates.csv`: `model`, `first_public_release_month`, `basis`, `source`, `note`. Used for `q5d_any_current_model`.

## results

`summary_by_group.csv`: `field`, `value`, `group`, `group_name`, `count`, `n`, `share`, `wilson_low`, `wilson_high`. The analysis set is the coded rows with `final_inclusion = yes` and `evaluates_a_defense = yes`.
