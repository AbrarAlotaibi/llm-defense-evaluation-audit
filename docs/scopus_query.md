# Scopus query

The Scopus search was run on 10 November 2026 in the advanced search form, with the same terms as the arXiv query applied to title, abstract and keywords, and publication years 2022 to 2026. It returned 5,340 documents.

**The exact string as logged by Scopus was not saved, and no copy was found in the study files.** The string below is a reconstruction from the term lists of the arXiv query and from the search log.

```
TITLE-ABS-KEY ( jailbreak OR jailbreaks OR jailbreaking OR jailbroken OR "prompt injection" OR "prompt injections" OR "indirect prompt injection" OR ( ( guardrail OR guardrails OR safeguard OR safeguards OR "safety classifier" OR "guard model" OR "safety filter" OR "content moderation" OR "malicious instructions" OR "harmful instructions" OR "harmful content" OR "harmful queries" OR "harmful requests" OR "harmful behaviors" OR "harmful outputs" OR "harmful responses" OR "red teaming" OR red-teaming OR over-refusal OR "safety alignment" OR "adversarial prompts" OR "safety detector" OR "unsafe content" ) AND ( LLM OR LLMs OR "language model" OR "language models" ) ) ) AND PUBYEAR > 2021 AND PUBYEAR < 2027
```

## Check of the reconstruction

`scripts/scopus_query_check.py` applies the reconstructed query to the title, abstract, author keywords and index keywords of the exported records, with word forms treated as Scopus treats them (plural, -ing, -ed, -er, hyphen as space, British and American spelling). Result of 18 November 2026:

- 5,327 of the 5,340 exported records (99.76%) satisfy the reconstructed query. The 13 others probably matched on a field that the export does not contain.
- Of the 24 distinct terms, 22 are the only matching term of at least one record. The two others, `jailbroken` and `indirect prompt injection`, are contained in other terms.

The check shows that the reconstruction is not narrower than the query that was run. It cannot show that it is not broader. The script needs the Scopus export, which is not part of this repository because Scopus content is licensed.
