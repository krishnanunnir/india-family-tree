"""Karthika-ASCII <-> Unicode Malayalam for the CEO Kerala SIR-2002 roll."""
import json
import unicodedata
from pathlib import Path

fwd = json.load(open(Path(__file__).parent / 'maptable.json', encoding='utf-8'))['map']  # unicode -> ascii
rev = {asc: uni for uni, asc in fwd.items()}
KEYS = sorted(rev, key=len, reverse=True)

# Glyphs the font draws BEFORE their consonant. Unicode stores them after it.
PRE_VOWELS = set('െേൈ')
RA_SIGN = '്ര'
# The map gives old-style chillus (letter + virama + joiner); normalize to modern atomic letters.
CHILLU = {'ണ്\u200d': 'ൺ', 'ന്\u200d': 'ൻ', 'ര്\u200d': 'ർ', 'ർ\u200d': 'ർ', 'ല്\u200d': 'ൽ', 'ള്\u200d': 'ൾ'}


def decode(s):
    """ASCII -> list of Unicode glyph tokens, still in font (visual) order."""
    out = []
    i = 0
    while i < len(s):
        for k in KEYS:
            if s.startswith(k, i):
                out.append(rev[k])
                i += len(k)
                break
        else:
            out.append(s[i])
            i += 1
    return out


def reorder(toks):
    """Move pre-drawn signs behind the consonant that follows them: ്ര first, then the vowel."""
    out = []
    pending = []
    for t in toks:
        if t in PRE_VOWELS or t == RA_SIGN:
            pending.append(t)
        else:
            out.append(t)
            if pending:
                out += sorted(pending, key=lambda x: x != RA_SIGN)
                pending = []
    return ''.join(out + pending)


def d(s):
    u = reorder(decode(s or ''))
    for old, new in CHILLU.items():
        u = u.replace(old, new)
    return unicodedata.normalize('NFC', u)


def encode(uni):
    """Unicode Malayalam -> Karthika-ASCII (for testing/calibration)."""
    b = 0
    out = ""
    i = 0
    while i < len(uni):
        for L in (3, 2, 1):
            ch = uni[i:i + L]
            if ch in fwd:
                a = fwd[ch]
                if ch == "ൈ":
                    if b:
                        b = 0
                        out = out[:-2] + a + out[-2] + out[-1]
                    else:
                        out = out[:-1] + a + out[-1]
                elif ch in ("ോ", "ൊ", "ൌ"):
                    if b:
                        b = 0
                        out = out[:-2] + a[0] + out[-2] + out[-1] + a[1]
                    else:
                        out = out[:-1] + a[0] + out[-1] + a[1]
                elif ch in ("്യേ", "്യെ"):
                    b = 0
                    out = out[:-1] + a[0] + out[-1] + a[1]
                elif ch in ("െ", "േ", "്ര"):
                    if b:
                        out = out[:-2] + a[0] + out[-2] + out[-1]
                        b = 0
                    else:
                        out = out[:-1] + a[0] + out[-1]
                    if ch == "്ര":
                        b = 1
                else:
                    b = 0
                    out = out + a
                i += L
                break
        else:
            out += uni[i]
            i += 1
    return out
