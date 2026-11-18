"""Citation counts from the Semantic Scholar Graph API (batch endpoint).

This is the script that was run on 10 November 2026, with file paths adapted.
Citation counts change daily. The counts used in the study are stored for the
426 screened records in data/screening/arxiv_screening.csv, and the resulting
group membership of every record is stored in data/search/arxiv_records.json.

Usage: python scripts/fetch_citations.py ARXIV_RECORDS.json OUTPUT.json
"""
import json, sys, time, urllib.request

URL = 'https://api.semanticscholar.org/graph/v1/paper/batch?fields=citationCount,venue,publicationVenue,publicationTypes,year,externalIds'
BATCH = 400


def main(records_path, out_path):
    ids = [r['arxiv_id'] for r in json.load(open(records_path, encoding='utf-8'))['records']]
    try:
        out = json.load(open(out_path))
    except Exception:
        out = {}
    for i in range(0, len(ids), BATCH):
        chunk = [x for x in ids[i:i + BATCH] if x not in out]
        if not chunk:
            continue
        result = None
        for attempt in range(8):
            try:
                request = urllib.request.Request(URL, data=json.dumps({'ids': ['ARXIV:' + x for x in chunk]}).encode(),
                                                 headers={'Content-Type': 'application/json'})
                result = json.load(urllib.request.urlopen(request, timeout=60))
                break
            except Exception:
                time.sleep(6 + 4 * attempt)
        if result is None:
            print('failed chunk', i)
            continue
        for arxiv_id, r in zip(chunk, result):
            out[arxiv_id] = None if r is None else dict(
                citations=r.get('citationCount'), venue=r.get('venue'),
                publication_venue=(r.get('publicationVenue') or {}).get('name'), types=r.get('publicationTypes'),
                year=r.get('year'), doi=(r.get('externalIds') or {}).get('DOI'))
        json.dump(out, open(out_path, 'w'))
        print(i, len(out), flush=True)
        time.sleep(3)
    print('done', len(out), 'not matched', sum(v is None for v in out.values()))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
