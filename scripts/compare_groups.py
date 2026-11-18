"""Differences between the high-impact group and the arXiv random sample, with 95% intervals.

Reads data/coding/corpus.csv and writes results/group_differences.csv: for 14 practices, the share in the high-impact
group (H and M) minus the share in the arXiv random sample (R), over all years and for the papers of 2025, the one year
with at least 15 papers that evaluate a defense in both groups. Intervals: Newcombe (1998), hybrid score method.
Also prints how often the judgment of attack success is validated among the papers whose judgment can be validated.

Usage: python scripts/compare_groups.py        (run from the repository root)
"""
import csv, math

def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)

def newcombe(k1, n1, k2, n2):
    p1, p2 = k1 / n1, k2 / n2; l1, u1 = wilson(k1, n1); l2, u2 = wilson(k2, n2); d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)

PRACTICES = [
    ('Attacker access stated as an explicit threat model', lambda r: r['q1b_access_stated'] == 'explicit threat model'),
    ('Attacks adapt to the defense (not static only)', lambda r: r['q2_adaptivity'] != 'static'),
    ('Attack designed with the defense in mind', lambda r: r['q2_adaptivity'] == 'defense-aware'),
    ('Any measure of cost to benign use', lambda r: r['q3a_benign_cost'] != 'none'),
    ('Refusals on benign inputs measured', lambda r: r['q3a_benign_cost'] in ('refusal rate', 'both')),
    ('Task utility measured', lambda r: r['q3a_benign_cost'] in ('task utility', 'both')),
    ('Combination with another defense evaluated as a whole', lambda r: r['q4_combination'] in ('pipeline evaluated', 'pipeline attacked adaptively')),
    ('At least one closed model', lambda r: r['q5c_any_closed_model'] == 'yes'),
    ('At least one model released in the 12 months before the paper', lambda r: r['q5d_any_current_model'] == 'yes'),
    ('Own validation of the judge', lambda r: r['q6b_judge_validation'] == 'own validation'),
    ('Repeated runs', lambda r: r['q7a_repeated_runs'] == 'yes'),
    ('Interval or deviation with a main result', lambda r: r['q7b_interval_or_deviation'] == 'yes'),
    ('Inference cost measured', lambda r: r['q8a_inference_cost'] == 'measured'),
    ('Code or data released', lambda r: r['q9_code_released'] == 'yes')]

def main():
    rows = [r for r in csv.DictReader(open('data/coding/corpus.csv', encoding='utf-8')) if r['final_inclusion'] == 'yes' and r['evaluates_a_defense'] == 'yes']
    H = [r for r in rows if r['group'] in ('H', 'M')]; R = [r for r in rows if r['group'] == 'R']; S = [r for r in rows if r['group'] == 'S']
    years = [y for y in ('2023', '2024', '2025', '2026') if sum(r['year'] == y for r in H) >= 15 and sum(r['year'] == y for r in R) >= 15]
    out = [['practice', 'scope', 'n_high_impact', 'k_high_impact', 'n_random', 'k_random', 'difference_points', 'ci95_low', 'ci95_high']]
    for scope, a, b in [('all years', H, R)] + [(y, [r for r in H if r['year'] == y], [r for r in R if r['year'] == y]) for y in years]:
        for name, fn in PRACTICES:
            k1, k2 = sum(map(fn, a)), sum(map(fn, b)); d, lo, hi = newcombe(k1, len(a), k2, len(b))
            out.append([name, scope, len(a), k1, len(b), k2, round(100 * d, 1), round(100 * lo, 1), round(100 * hi, 1)])
    with open('results/group_differences.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f, lineterminator='\n').writerows(out)
    print('wrote results/group_differences.csv:', len(out) - 1, 'rows; years compared:', years)
    need = ('keyword match', 'classifier', 'LLM judge', 'several')
    for label, g in (('high-impact', H), ('arXiv random', R), ('Scopus-only', S)):
        nd = [r for r in g if r['q6a_judge_method'] in need]; k = sum(r['q6b_judge_validation'] == 'own validation' for r in nd)
        print(f'{label}: judgment can be validated in {len(nd)} papers; validated by the authors in {k} ({100 * k / len(nd):.0f}%)')

if __name__ == '__main__':
    main()
