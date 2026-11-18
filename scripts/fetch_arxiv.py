"""Run the arXiv search of the audit through the public arXiv API.

This is the script that produced the search result on 10 November 2026, with
file paths adapted to this repository. A new run returns the records that match
the query on the day it is run, so the count will differ from the archived one.

Usage: python scripts/fetch_arxiv.py OUTPUT.json   (run from the repository root)
"""
import datetime, json, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

NS = {'a': 'http://www.w3.org/2005/Atom', 'x': 'http://arxiv.org/schemas/atom', 'o': 'http://a9.com/-/spec/opensearch/1.1/'}
PAGE = 500


def main(out_path):
    query = open('data/search/arxiv_query.txt', encoding='utf-8').read().strip()
    records, start, total, pages = {}, 0, None, []
    while True:
        url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(
            {'search_query': query, 'start': start, 'max_results': PAGE, 'sortBy': 'submittedDate', 'sortOrder': 'ascending'})
        entries = []
        for attempt in range(5):
            try:
                root = ET.fromstring(urllib.request.urlopen(url, timeout=120).read().decode())
                entries = root.findall('a:entry', NS)
                total = int(root.find('o:totalResults', NS).text)
                if entries or start >= total:
                    break
            except Exception as error:  # the API sometimes returns an empty page; wait and retry
                print('retry', start, error)
            time.sleep(8)
        pages.append((start, len(entries)))
        for e in entries:
            versioned = e.find('a:id', NS).text.split('/abs/')[-1]
            base = re.sub(r'v\d+$', '', versioned)
            text = lambda tag: (e.find(tag, NS).text or '').strip() if e.find(tag, NS) is not None else ''
            primary = e.find('x:primary_category', NS)
            records[base] = dict(
                arxiv_id=base, version_at_search=versioned,
                title=re.sub(r'\s+', ' ', text('a:title')), abstract=re.sub(r'\s+', ' ', text('a:summary')),
                first_submitted=text('a:published')[:10], last_updated=text('a:updated')[:10],
                authors=[a.find('a:name', NS).text for a in e.findall('a:author', NS)],
                categories=[c.get('term') for c in e.findall('a:category', NS)],
                primary_category=primary.get('term') if primary is not None else '',
                journal_ref=text('x:journal_ref'), doi=text('x:doi'))
        start += PAGE
        if total is None or start >= total:
            break
        time.sleep(3.2)  # arXiv asks for at most one request every three seconds
    json.dump(dict(query=query, run_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), total_reported=total,
                   pages=pages, records=list(records.values())), open(out_path, 'w', encoding='utf-8'), ensure_ascii=False)
    print('total reported', total, 'unique records', len(records))


if __name__ == '__main__':
    main(sys.argv[1])
