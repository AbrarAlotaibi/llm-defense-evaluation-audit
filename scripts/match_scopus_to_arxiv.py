"""Match a Scopus export to the arXiv search result.

A Scopus record is matched to an arXiv record (1) by DOI, (2) by identical
normalized title, or (3) by token overlap of the titles (Jaccard 0.8 or more,
at least four content tokens). Records without a match are "Scopus-only".

The Scopus export itself is not distributed with this repository. To rerun the
step, export the search result from Scopus as CSV (all fields) and pass its
path. The result of the match that was used in the study is stored without
titles or abstracts in data/search/scopus_records_min.csv.

Usage: python scripts/match_scopus_to_arxiv.py SCOPUS_EXPORT.csv OUTPUT.json
"""
import collections, csv, json, re, sys

STOP = set('a an the of for in on and to with via by from is are as at into using towards toward against '
           'large language model models llm llms'.split())


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def tokens(s):
    return frozenset(t for t in norm(s).split() if t not in STOP and len(t) > 1)


def main(export_path, out_path):
    csv.field_size_limit(10 ** 9)
    rows = list(csv.DictReader(open(export_path, encoding='utf-8-sig')))
    arxiv = json.load(open('data/search/arxiv_records.json', encoding='utf-8'))['records']
    by_title = {norm(r['title']): r['arxiv_id'] for r in arxiv}
    by_doi = {(r.get('doi') or '').lower(): r['arxiv_id'] for r in arxiv if r.get('doi')}
    index, arxiv_tokens = collections.defaultdict(set), {}
    for r in arxiv:
        arxiv_tokens[r['arxiv_id']] = tokens(r['title'])
        for t in arxiv_tokens[r['arxiv_id']]:
            index[t].add(r['arxiv_id'])

    def match(row):
        doi = (row.get('DOI') or '').lower()
        if doi and doi in by_doi:
            return by_doi[doi], 'doi'
        title = norm(row.get('Title'))
        if title in by_title:
            return by_title[title], 'title'
        tk = tokens(row.get('Title'))
        if len(tk) >= 4:
            counts = collections.Counter()
            for t in tk:
                for arxiv_id in index.get(t, ()):
                    counts[arxiv_id] += 1
            best, best_score = None, 0
            for arxiv_id, common in counts.most_common(8):
                score = common / len(tk | arxiv_tokens[arxiv_id])
                if score > best_score:
                    best, best_score = arxiv_id, score
            if best_score >= 0.8:
                return best, 'fuzzy'
        return None, None

    out, how = [], collections.Counter()
    for row in rows:
        arxiv_id, method = match(row)
        how[method] += 1
        out.append(dict(eid=row.get('EID'), year=row.get('Year'), document_type=row.get('Document Type'), doi=row.get('DOI'),
                        matched_arxiv_id=arxiv_id, match_method=method))
    json.dump(out, open(out_path, 'w'))
    print('records', len(out), 'match methods', dict(how), 'Scopus-only', sum(1 for o in out if not o['matched_arxiv_id']))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
