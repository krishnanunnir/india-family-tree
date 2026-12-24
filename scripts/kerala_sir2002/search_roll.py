"""Search local SIR-2002 JSONL for candidate records or full households.

Same-field flags act as OR spelling variants; different fields act as AND.
Reminder: printed roll ages are often frozen at first enrollment (never subtract
for birth year), and co-resident women printed with 'പി' are frequently wives.
"""
import argparse
import json
import unicodedata

FIELDS = {
    'name': ('name_ml', 'last_ml'),
    'relative': ('rname_ml', 'rlast_ml'),
    'house': ('house_ml',),
}
OUT_KEYS = (
    'source', 'page', 'ac', 'part', 'sec', 'house_no', 'sl',
    'sex', 'age', 'name_ml', 'last_ml', 'rtype_ml', 'rname_ml', 'rlast_ml', 'house_ml',
)


def norm(text):
    text = unicodedata.normalize('NFC', str(text or '').casefold())
    return ''.join(c for c in text if c.isalnum() or unicodedata.category(c).startswith('M'))


def matches(row, filters):
    for key, variants in filters.items():
        if not variants:
            continue
        value = norm(' '.join(str(row.get(k, '')) for k in FIELDS[key]))
        if not any(norm(v) and norm(v) in value for v in variants):
            return False
    return True


def compact(row):
    return {k: row.get(k) for k in OUT_KEYS}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+')
    for key in FIELDS:
        parser.add_argument('--' + key, action='append')
    parser.add_argument(
        '--household',
        action='store_true',
        help='Return every co-resident voter sharing (ac, part, sec, house_no) with a matched row',
    )
    args = parser.parse_args()
    filters = {key: getattr(args, key) for key in FIELDS}
    if not any(filters.values()):
        parser.error('Supply --name, --relative or --house')

    rows = []
    for path in args.files:
        with open(path, encoding='utf-8') as stream:
            for line in stream:
                rows.append(json.loads(line))

    matched = [r for r in rows if matches(r, filters)]
    if args.household:
        hh_keys = {(r.get('ac'), r.get('part'), r.get('sec'), r.get('house_no')) for r in matched}
        output = [r for r in rows if (r.get('ac'), r.get('part'), r.get('sec'), r.get('house_no')) in hh_keys]
    else:
        output = matched

    for row in output:
        print(json.dumps(compact(row), ensure_ascii=False))


if __name__ == '__main__':
    main()
