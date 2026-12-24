#!/usr/bin/env python3
"""Legacy non-Unicode Indian font decoders (currently Kruti Dev 010 -> Unicode Devanagari).

Many 1995-2015 Hindi/Marathi government PDFs (UP, Bihar, MP, Rajasthan,
Uttarakhand, Haryana, Chhattisgarh, Jharkhand, HP, Delhi electoral rolls,
land records, gazettes) embed Devanagari text in Kruti Dev 010 / DevLys 010
ASCII glyph order.

Usage:
  echo 'jke dqekj' | python3 scripts/legacy_fonts.py krutidev
  python3 scripts/legacy_fonts.py krutidev --file extracted.txt
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Ordered replacement pairs: longer multi-character ligatures MUST precede single characters.
# Derived from the standard public Kruti Dev 010 / DevLys 010 glyph table.
KRUTI_PAIRS: list[tuple[str, str]] = [
    # Special multi-char vowel/conjunct sequences first
    ("‘", '"'),
    ("’", '"'),
    ("“", "'"),
    ("”", "'"),
    ("ñ", "॰"),
    ("Q+Z", "QZ+"),
    ("sas", "sa"),
    ("aa", "a"),
    (")Z", "र्द्ध"),
    ("ZZ", "Z"),
    ("‘", '"'),
    ("’", '"'),
    ("ƒ", "१"),
    ("„", "२"),
    ("…", "३"),
    ("†", "४"),
    ("‡", "५"),
    ("ˆ", "६"),
    ("‰", "७"),
    ("Š", "८"),
    ("‹", "९"),
    ("Œ", "०"),
    ("¶+", "फ़्"),
    ("d+", "क़"),
    ("[+k", "ख़"),
    ("[+", "ख़्"),
    ("x+", "ग़"),
    ("T+", "ज़्"),
    ("t+", "ज़"),
    ("M+", "ड़"),
    ("<+", "ढ़"),
    ("Q+", "फ़"),
    (";+", "य़"),
    ("j+", "ऱ"),
    ("u+", "ऩ"),
    ("Ùk", "त्त"),
    ("Ù", "त्त्"),
    ("ä", "क्त"),
    ("–", "दृ"),
    ("—", "कृ"),
    ("é", "न्न"),
    ("™", "न्न्"),
    ("=kk", "त्र"),
    ("f=k", "त्रि"),
    ("à", "ह्न"),
    ("á", "ह्य"),
    ("â", "हृ"),
    ("ã", "ह्म"),
    ("ºz", "ह्र"),
    ("º", "ह्"),
    ("í", "द्द"),
    ("{k", "क्ष"),
    ("{", "क्ष्"),
    ("=", "त्र"),
    ("«", "त्र्"),
    ("Nî", "छ्य"),
    ("Vî", "ट्य"),
    ("Bî", "ठ्य"),
    ("Mî", "ड्य"),
    ("<î", "ढ्य"),
    ("|", "द्य"),
    ("K", "ज्ञ"),
    ("}", "द्व"),
    ("J", "श्र"),
    ("Vª", "ट्र"),
    ("Mª", "ड्र"),
    ("<ªª", "ढ्र"),
    ("Nª", "छ्र"),
    ("Ø", "क्र"),
    ("Ý", "फ्र"),
    ("nzZ", "र्द्र"),
    ("æ", "द्र"),
    ("ç", "प्र"),
    ("Á", "प्र"),
    ("xz", "ग्र"),
    ("#", "रु"),
    (":", "रू"),
    ("v‚", "ऑ"),
    ("vks", "ओ"),
    ("vkS", "औ"),
    ("vk", "आ"),
    ("v", "अ"),
    ("b±", "ईं"),
    ("Ã", "ई"),
    ("bZ", "ई"),
    ("b", "इ"),
    ("m", "उ"),
    ("Å", "ऊ"),
    (",s", "ऐ"),
    (",", "ए"),
    ("_", "ऋ"),
    ("ô", "क्क"),
    ("d", "क"),
    ("Dk", "क"),
    ("D", "क्"),
    ("£", "र्f"),
    ("[k", "ख"),
    ("[", "ख्"),
    ("x", "ग"),
    ("Xk", "ग"),
    ("X", "ग्"),
    ("Ä", "घ"),
    ("?k", "घ"),
    ("?", "घ्"),
    ("³", "ङ"),
    ("pkS", "चौ"),
    ("p", "च"),
    ("Pk", "च"),
    ("P", "च्"),
    ("N", "छ"),
    ("t", "ज"),
    ("Tk", "ज"),
    ("T", "ज्"),
    (">", "झ"),
    ("÷", "झ्"),
    ("¥", "ञ"),
    ("ê", "ट्ट"),
    ("ë", "ट्ठ"),
    ("V", "ट"),
    ("B", "ठ"),
    ("ì", "ड्ड"),
    ("ï", "ड्ढ"),
    ("M+", "ड़"),
    ("<+", "ढ़"),
    ("M", "ड"),
    ("<", "ढ"),
    (".k", "ण"),
    (".", "ण्"),
    ("r", "त"),
    ("Rk", "त"),
    ("R", "त्"),
    ("Fk", "थ"),
    ("F", "थ्"),
    ("n", "द"),
    ("/", "ध"),
    ("èk", "ध"),
    ("è", "ध्"),
    ("Ë", "ध्"),
    ("Ì", "ध्"),
    ("u", "न"),
    ("Uk", "न"),
    ("U", "न्"),
    ("i", "प"),
    ("Ik", "प"),
    ("I", "प्"),
    ("Q", "फ"),
    ("¶", "फ्"),
    ("c", "ब"),
    ("Ck", "ब"),
    ("C", "ब्"),
    ("Hk", "भ"),
    ("H", "भ्"),
    ("e", "म"),
    ("Ek", "म"),
    ("E", "म्"),
    (";", "य"),
    ("¸", "य्"),
    ("j", "र"),
    ("y", "ल"),
    ("Yk", "ल"),
    ("Y", "ल्"),
    ("G", "ळ"),
    ("o", "व"),
    ("Ok", "व"),
    ("O", "व्"),
    ("'k", "श"),
    ("'", "श्"),
    ("\"k", "ष"),
    ("\"", "ष्"),
    ("l", "स"),
    ("Lk", "स"),
    ("L", "स्"),
    ("g", "ह"),
    ("È", "ीं"),
    ("z", "्र"),
    ("Ì", "द्द"),
    ("Í", "ट्ट"),
    ("Î", "ट्ठ"),
    ("Ï", "ड्ड"),
    ("Ñ", "कृ"),
    ("Ò", "भ"),
    ("Ó", "्य"),
    ("Ô", "ड्ढ"),
    ("Ö", "झ्"),
    ("×", "क्र"),
    ("Ø", "क्र"),
    ("Ù", "त्त्"),
    ("Ú", "फ्र"),
    ("Û", "्य"),
    ("Ük", "श्व"),
    ("Ü", "श्व्"),
    ("Ý", "फ्र"),
    ("Þ", "ह्न"),
    ("ß", "द्व"),
    ("à", "ह्न"),
    ("á", "ह्य"),
    ("â", "हृ"),
    ("ã", "ह्म"),
    ("ä", "क्त"),
    ("å", "त्र्"),
    ("æ", "द्र"),
    ("ç", "प्र"),
    ("è", "ध्"),
    ("é", "न्न"),
    ("ê", "ट्ट"),
    ("ë", "ट्ठ"),
    ("ì", "ड्ड"),
    ("í", "द्द"),
    ("î", "्य"),
    ("ï", "ड्ढ"),
    # Matras & diacritics
    ("ks", "ो"),
    ("kS", "ौ"),
    ("k", "ा"),
    ("h", "ी"),
    ("q", "ु"),
    ("w", "ू"),
    ("`", "ृ"),
    ("s", "े"),
    ("S", "ै"),
    ("a", "ं"),
    ("¡", "ँ"),
    ("%", "ः"),
    ("W", "ॅ"),
    ("•", "·"),
    ("·", "∙"),
    ("∙", "•"),
    ("~j", "्र"),
    ("~", "्"),
    ("+", "़"),
    ("^", "‘"),
    ("*", "’"),
    ("Þ", "“"),
    ("ß", "”"),
    ("(", ";"),
    ("¼", "("),
    ("½", ")"),
    ("¿", "{"),
    ("À", "}"),
    ("¾", "="),
    ("A", "।"),
    ("-", "-"),
    ("&", "-"),
    ("Œ", "०"),
    ("]", ","),
    ("@", "/"),
    (" ", " "),
]

DEVANAGARI_MATRAS = set("ािीुूृॅेैोौ्ंँः़")


def _move_short_i(text: str) -> str:
    """Move Kruti Dev pre-base 'f' (ि) behind the following consonant/conjunct cluster."""
    chars = list(text)
    out: list[str] = []
    i = 0
    n = len(chars)
    while i < n:
        if chars[i] == "f":
            # Consume the consonant cluster following 'f': (C + halant)* + C [+ nukta]
            j = i + 1
            if j >= n:
                out.append("ि")
                i += 1
                continue
            cluster: list[str] = []
            while j < n:
                cluster.append(chars[j])
                j += 1
                if j < n and chars[j] == "़":
                    cluster.append(chars[j])
                    j += 1
                if j < n and chars[j] == "्":
                    cluster.append(chars[j])
                    j += 1
                    continue
                break
            out.extend(cluster)
            out.append("ि")
            i = j
        else:
            out.append(chars[i])
            i += 1
    return "".join(out)


def _move_reph(text: str) -> str:
    """Move Kruti Dev 'Z' (reph र्) before the preceding syllable cluster."""
    out: list[str] = []
    for ch in text:
        if ch != "Z":
            out.append(ch)
            continue
        # Walk backwards across matras, then the base consonant (and any halant-linked conjuncts)
        idx = len(out) - 1
        while idx >= 0 and out[idx] in DEVANAGARI_MATRAS:
            idx -= 1
        # Step back over the base consonant and preceding C+् conjuncts
        while idx >= 0:
            if idx - 1 >= 0 and out[idx - 1] == "्":
                idx -= 2
                continue
            break
        insert_at = max(idx, 0)
        out[insert_at:insert_at] = ["र", "्"]
    return "".join(out)


def krutidev_to_unicode(text: str) -> str:
    """Convert Kruti Dev 010 / DevLys 010 ASCII text to Unicode Devanagari."""
    if not text:
        return ""
    s = text
    # Normalize common Kruti Dev pre-reph/matra combos before mapping
    s = s.replace("fZ", "Zf")
    # Handle '±' (bindu/chandrabindu over short-i or standalone)
    s = s.replace("±", "ं")
    # Apply longest-first glyph replacements (skipping bare 'f' and 'Z' until reordering)
    for src, dst in KRUTI_PAIRS:
        if src in s:
            s = s.replace(src, dst)
    # Handle rare 'र्f' introduced by '£'
    s = s.replace("र्f", "fZ")
    # Reorder pre-base 'f' -> 'ि', then post-base 'Z' -> 'र्'
    s = _move_short_i(s)
    s = _move_reph(s)
    # Clean up redundant halants before matras (e.g., from half-form + 'k' -> full form)
    s = s.replace("्ा", "")
    s = s.replace("्ो", "े")
    s = s.replace("्ौ", "ै")
    return s


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("encoding", choices=("krutidev",), help="Legacy font encoding to decode")
    parser.add_argument("--file", type=Path, help="Input text file (reads stdin if omitted)")
    args = parser.parse_args()

    raw = args.file.read_text(encoding="utf-8") if args.file else sys.stdin.read()
    if args.encoding == "krutidev":
        sys.stdout.write(krutidev_to_unicode(raw))


if __name__ == "__main__":
    main()
