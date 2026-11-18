"""Reproduce the two random samples of the audit.

Random group (R): 300 arXiv records with fewer than 200 citations, allocated
by year of first submission, seed 20261110. The census was later extended to
100 or more citations; five of the 300 sampled records have 100 to 199
citations and were moved to the census (group M), so the random group of the
paper has 295 records. The draw itself is unchanged.
Scopus-only group (S): 160 Scopus records of research document types that
matched no arXiv record, allocated by publication year, seed 20261111.

In both draws the candidate records are sorted by identifier, and the years
are sampled in ascending order from one random number generator.

Usage: python scripts/draw_samples.py        (run from the repository root)
The script prints whether each draw equals the sample stored in data/.
"""
import csv, json, random, collections

R_ALLOCATION = {'2023': 9, '2024': 47, '2025': 97, '2026': 147}                  # of 6,445 records
S_ALLOCATION = {'2022': 1, '2023': 3, '2024': 17, '2025': 50, '2026': 89}        # of 3,447 records
RESEARCH_TYPES = {'Conference paper', 'Article', 'Review', 'Book chapter', 'Short survey', 'Data paper', 'Letter', 'Note'}


def draw(ids_by_year, allocation, seed):
    rng = random.Random(seed)
    sample = []
    for year in sorted(allocation):
        sample += rng.sample(ids_by_year[year], allocation[year])
    return sample


def main():
    records = json.load(open('data/search/arxiv_records.json', encoding='utf-8'))['records']
    rest = sorted((r for r in records if not r['high_impact']), key=lambda r: r['arxiv_id'])
    by_year = collections.defaultdict(list)
    for r in rest:
        by_year[r['first_submitted'][:4]].append(r['arxiv_id'])
    drawn = set(draw(by_year, R_ALLOCATION, 20261110))
    stored = {r['arxiv_id'] for r in records if r['in_random_sample']}
    print(f'arXiv random draw: candidates {len(rest)}, drawn {len(drawn)}, equals stored sample: {drawn == stored}')
    final = [r for r in records if r['group'] == 'R']
    moved = [r['arxiv_id'] for r in records if r['in_random_sample'] and r['group'] == 'M']
    print(f'  random group after the census was extended to 100 citations: {len(final)} records; moved to the census: {sorted(moved)}')

    rows = list(csv.DictReader(open('data/search/scopus_records_min.csv', encoding='utf-8')))
    only = sorted((r for r in rows if not r['matched_arxiv_id'] and r['document_type'] in RESEARCH_TYPES), key=lambda r: r['eid'])
    by_year = collections.defaultdict(list)
    for r in only:
        by_year[r['year']].append(r['eid'])
    drawn = set(draw(by_year, S_ALLOCATION, 20261111))
    stored = {r['eid'] for r in rows if r['in_scopus_only_sample'] == 'yes'}
    print(f'Scopus-only group: candidates {len(only)}, drawn {len(drawn)}, equals stored sample: {drawn == stored}')


if __name__ == '__main__':
    main()
