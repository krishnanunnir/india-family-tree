"""Parse CEO Kerala SIR-2002 booth PDFs (pdftotext -layout, Karthika-ASCII) to JSONL.

Columns: AC PART SL SEC HOUSE_NO | FM_NM LAST_NM RLN_TYPE RLN_FM_NM [RLN_LAST_NM] [ID] | PSL SEX AGE HOUSE_NAME
EPIC voter IDs are intentionally dropped from output to avoid storing unnecessary PII.
Usage: python3 parse_sir2002.py <pdf>...  -> prints JSONL to stdout
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from parse_roll import d

ROW = re.compile(
    r'^\s*(\d{3})\s+(\d{3})\s+(\d+)\s+(\d+)\s+(\d+)\s+(.+?)\s+(\d+)\s+([MF])\s+(\d+)\s+(.+)$'
)
ID_RE = re.compile(r'^(?:[A-Z]{3}\d{7}|\d{6})$')
REL_CODES = {'പി', 'ഭ', 'മാ'}  # relation codes printed on the 2002 roll


def parse_middle(blob):
    """Split 'name [surname...] code relative [relative-surname...] [id]'."""
    toks = blob.split()
    if not toks:
        return '', '', '', '', '', ''
    fm, rest, idno = toks[0], toks[1:], ''
    if len(rest) >= 2 and ID_RE.match(rest[-1]):
        idno = rest.pop()
    codes = [i for i, t in enumerate(rest) if d(t) in REL_CODES]
    if len(codes) != 1 or codes[0] == len(rest) - 1:
        # Preserve unsplit text when initials could be mistaken for relation codes.
        return fm, ' '.join(rest), '', '', '', idno
    ri = codes[0]
    return (
        fm,
        ' '.join(rest[:ri]),
        ''.join(rest[ri:ri + 1]),
        ''.join(rest[ri + 1:ri + 2]),
        ' '.join(rest[ri + 2:]),
        idno,
    )


def ml(s):
    # PDF column wrapping inserts line-break hyphens inside words; drop them so names match.
    return d(s.replace('-', ''))


def record(ac, part, sl, sec, hno, middle, psl, sex, age, house):
    fm, last, rtype, rfm, rlast, _idno = parse_middle(middle)
    house = house.strip()
    return dict(
        ac=ac,
        part=part,
        sl=sl,
        sec=sec,
        house_no=hno,
        name=fm,
        last=last,
        rtype=rtype,
        rname=rfm,
        rlast=rlast,
        psl=psl,
        sex=sex,
        age=age,
        house=house,
        name_ml=ml(fm),
        rname_ml=ml(rfm),
        house_ml=ml(house),
        last_ml=ml(last),
        rlast_ml=ml(rlast),
        rtype_ml=ml(rtype),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', nargs='+')
    for pdf in parser.parse_args().pdf:
        txt = subprocess.run(
            ['pdftotext', '-layout', str(Path(pdf).resolve()), '-'],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        count = 0
        for page, body in enumerate(txt.split(chr(12)), 1):
            for line in body.splitlines():
                m = ROW.match(line)
                if m:
                    row = record(*m.groups())
                    row.update(source=Path(pdf).name, page=page)
                    print(json.dumps(row, ensure_ascii=False))
                    count += 1
        print(f'{pdf}: {count} rows', file=sys.stderr)
        if not count:
            raise SystemExit('No matching rows. Check layout and text layer.')


if __name__ == '__main__':
    main()
