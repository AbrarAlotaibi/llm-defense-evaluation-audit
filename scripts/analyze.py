"""Counts and Wilson 95% intervals for each audit field, by group.

Reads data/coding/corpus.csv and writes results/summary_by_group.csv.
The analysis set is: final_inclusion = yes and evaluates_a_defense = yes.
Rows whose coding_status is not "coded" are left out and reported.

Usage: python scripts/analyze.py        (run from the repository root)
"""
import csv, math, collections

FIELDS = ['q1b_access_stated', 'q2_adaptivity', 'q3a_benign_cost', 'q3c_borderline_benign', 'q4_combination',
          'q5c_any_closed_model', 'q5d_any_current_model', 'q6a_judge_method', 'q6b_judge_validation',
          'q7a_repeated_runs', 'q7b_interval_or_deviation', 'q8a_inference_cost', 'q9_code_released']
# H and M together are the high-impact group of the paper: the census of arXiv records with 100 or more citations.
GROUPS = [('H+M', 'high-impact census, 100 or more citations'), ('H', '200 or more citations'), ('M', '100 to 199 citations'),
          ('R', 'arXiv random sample, fewer than 100 citations'), ('S', 'Scopus-only random sample')]


def wilson(k, n, z=1.959964):
    if n == 0:
        return (float('nan'), float('nan'))
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def main():
    rows = list(csv.DictReader(open('data/coding/corpus.csv', encoding='utf-8')))
    pending = [r for r in rows if r['coding_status'] != 'coded']
    coded = [r for r in rows if r['coding_status'] == 'coded']
    analysis = [r for r in coded if r['final_inclusion'] == 'yes' and r['evaluates_a_defense'] == 'yes']
    print(f'rows {len(rows)}, coded {len(coded)}, pending {len(pending)}, included {sum(r["final_inclusion"] == "yes" for r in coded)}, analysis set {len(analysis)}')
    out = [['field', 'value', 'group', 'group_name', 'count', 'n', 'share', 'wilson_low', 'wilson_high']]
    for g, name in GROUPS:
        sub = [r for r in analysis if r['group'] in g.split('+')]
        print(f'  group {g}: {len(sub)} papers')
        for f in FIELDS:
            counts = collections.Counter(r[f] for r in sub)
            for value in sorted(counts):
                k, n = counts[value], len(sub)
                lo, hi = wilson(k, n)
                out.append([f, value, g, name, k, n, f'{k / n:.4f}', f'{lo:.4f}', f'{hi:.4f}'])
    with open('results/summary_by_group.csv', 'w', newline='', encoding='utf-8') as fh:
        csv.writer(fh, lineterminator='\n').writerows(out)
    print(f'wrote results/summary_by_group.csv ({len(out) - 1} rows)')


if __name__ == '__main__':
    main()
