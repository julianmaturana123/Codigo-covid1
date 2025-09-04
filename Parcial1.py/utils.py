import unicodedata
from typing import Iterable, Dict, Optional, List

def strip_accents(s: str) -> str:
    if s is None:
        return ""
    nfkd = unicodedata.normalize("NFKD", s)
    s = "".join([c for c in nfkd if not unicodedata.combining(c)])
    return s

def canonical(key: str) -> str:
    if key is None:
        return ""
    k = strip_accents(key).lower()
    k = k.replace(" ", "_")
    return k

def pick_first_existing(candidates: Iterable[str], available: Iterable[str]) -> Optional[str]:
    av_map = {canonical(a): a for a in available}
    for c in candidates:
        if canonical(c) in av_map:
            return av_map[canonical(c)]
    return None

def compute_column_widths(rows: List[Dict[str, str]], headers: List[str], max_width: int = 30):
    widths = [min(max(len(h), *(len(str(r.get(h, ""))) for r in rows)), max_width) for h in headers]
    return widths

def format_row(values, widths, aligns):
    parts = []
    for v, w, a in zip(values, widths, aligns):
        parts.append(("{:" + a + str(w) + "}").format("" if v is None else str(v)))
    return " | ".join(parts)
