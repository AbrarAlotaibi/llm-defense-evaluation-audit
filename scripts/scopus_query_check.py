"""Checks the reconstructed Scopus query against the exported records (scopus_export.csv).

The exact string as logged by Scopus was not saved. This script applies the reconstructed query to the title, abstract,
author keywords and index keywords of every exported record, with word forms treated as Scopus treats them
(plural, -ing, -ed, -er; hyphen as space; British and American spelling of behavior).
Run in this folder:  python scopus_query_check.py
"""
import csv, re, collections
csv.field_size_limit(10**9)
rows = list(csv.DictReader(open('scopus_export.csv', encoding='utf-8-sig')))
ATTACK = ['jailbreak', 'jailbreaks', 'jailbreaking', 'jailbroken', 'prompt injection', 'prompt injections', 'indirect prompt injection']
SAFETY = ['guardrail', 'guardrails', 'safeguard', 'safeguards', 'safety classifier', 'guard model', 'safety filter', 'content moderation',
          'malicious instructions', 'harmful instructions', 'harmful content', 'harmful queries', 'harmful requests', 'harmful behaviors',
          'harmful outputs', 'harmful responses', 'red teaming', 'red-teaming', 'over-refusal', 'safety alignment', 'adversarial prompts',
          'safety detector', 'unsafe content']
LLM = ['LLM', 'LLMs', 'language model', 'language models']
norm = lambda s: ' ' + re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip() + ' '
def stem(w):
    w = re.sub(r'(ies|es|s|ing|ed)$', '', w) if len(w) > 4 else w
    return w.replace('behaviour', 'behavior')
def rx(term):
    ws = [stem(w) for w in re.sub(r'[^a-z0-9]+', ' ', term.lower()).split()]
    return re.compile(' ' + ' '.join(w.replace('behavior', 'behaviou?r') + r'(?:s|es|ies|y|ing|ed|er|ers)?' for w in ws) + ' ')
key = lambda t: ' '.join(stem(w) for w in re.sub(r'[^a-z0-9]+', ' ', t.lower()).split())
A = {key(t): rx(t) for t in ATTACK}; S = {key(t): rx(t) for t in SAFETY}; L = {key(t): rx(t) for t in LLM}
ok = 0; sole = collections.Counter(); miss = []
for r in rows:
    x = norm(' . '.join([r['Title'], r['Abstract'], r['Author Keywords'], r['Index Keywords']]))
    a = [k for k, p in A.items() if p.search(x)]; s = [k for k, p in S.items() if p.search(x)]; l = [k for k, p in L.items() if p.search(x)]
    if a or (s and l):
        ok += 1
        if a and not (s and l) and len(a) == 1: sole[a[0]] += 1
        if (s and l) and not a and len(s) == 1: sole[s[0]] += 1
    else:
        miss.append(r['EID'] + ' ' + r['Title'][:90])
print(f'records {len(rows)}; satisfy the reconstructed query {ok} ({100 * ok / len(rows):.2f}%)')
print('records that do not:', len(miss)); [print('  ', m) for m in miss[:20]]
print('term stems that are the only matching term of at least one record:', len(sole), 'of', len(set(A) | set(S)))
print('  never the only matching term:', sorted((set(A) | set(S)) - set(sole)))
