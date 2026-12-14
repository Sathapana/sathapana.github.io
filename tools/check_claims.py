#!/usr/bin/env python3
"""Check that a project's claim is one claim, not three copies that drifted.

The same Problem / Solution / Impact text is written into three places:

    index.html                                 the homepage card (also the CV)
    projects/index.html                        the catalogue card
    projects/<slug>/index.html                 the case study head

and the two cards again in French. Nothing in the build compares them, so a
correction made in one place leaves the others asserting the old figure — the
failure mode that put "590,000 stock-days" and "70–90%" on a printed CV after
the cards had been fixed.

    python tools/check_claims.py            # exit 1 on any divergence

Stdlib only, like the rest of tools/.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# case-study pages that mirror a homepage card
CASE_STUDIES = {
    "greenhouse": "projects/greenhouse-anomaly-detection/index.html",
    "penny": "projects/penny-stock-survival/index.html",
}


def text(node: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", node))).strip()


def cards(path: Path) -> dict[str, list[str]]:
    """Problem / Solution / Impact of every <article id=...> in the file."""
    if not path.exists():
        return {}
    source = path.read_text(encoding="utf-8")
    out: dict[str, list[str]] = {}
    for m in re.finditer(r'<article[^>]*\bid="([a-z0-9-]+)"[^>]*>(.*?)</article>', source, re.S):
        out[m.group(1)] = [text(d) for d in re.findall(r"<dd>(.*?)</dd>", m.group(2), re.S)]
    return out


def head(path: Path) -> list[str]:
    """The case-study head: the dd list before the first <section> after the header."""
    if not path.exists():
        return []
    source = path.read_text(encoding="utf-8")
    m = re.search(r"<dl class=\"psi[^\"]*\">(.*?)</dl>", source, re.S)
    return [text(d) for d in re.findall(r"<dd>(.*?)</dd>", m.group(1), re.S)] if m else []


# An identifier is not a quantity: J-1, E2, AC1, DE440s, P.1.
_IDENT = re.compile(r"\b[A-Za-z]{1,4}[-.]?\d+(?:\.\d+)*[a-z]?\b")


def _canon(token: str) -> str:
    t = token.replace("\u00a0", "").replace("\u202f", "").replace(" ", "")
    if re.fullmatch(r"\d{1,3}(,\d{3})+", t):      # 1,018 -> 1018
        return t.replace(",", "")
    if re.fullmatch(r"\d+,\d{1,2}", t):           # 0,87  -> 0.87
        return t.replace(",", ".")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", t):     # 1.018 -> 1018
        return t.replace(".", "")
    return t.rstrip(".,")


def numbers(sentence: str) -> set[str]:
    """The distinct quantities in a sentence, FR and EN written the same way."""
    sentence = sentence.replace("\u00a0", " ").replace("\u202f", " ")
    sentence = _IDENT.sub(" ", sentence)
    return {_canon(m.group(0)) for m in re.finditer(r"\d[\d .,]*\d|\d", sentence)}


def compare(label: str, a: list[str], b: list[str], problems: list[str]) -> None:
    if not a or not b:
        problems.append(f"{label}: one side is missing the card ({len(a)} vs {len(b)} fields)")
        return
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            field = ("Problem", "Solution", "Impact")[i] if i < 3 else f"dd{i}"
            problems.append(f"{label} {field}:\n    A: {x[:200]}\n    B: {y[:200]}")


def main() -> int:
    argv = sys.argv[1:]
    problems: list[str] = []
    home = cards(ROOT / "index.html")
    catalog = cards(ROOT / "projects/index.html")
    home_fr = cards(ROOT / "fr/index.html")
    catalog_fr = cards(ROOT / "fr/projects/index.html")
    heads = {pid: head(ROOT / path) for pid, path in CASE_STUDIES.items()}

    for pid in home:
        compare(f"{pid} home/catalog", home[pid], catalog.get(pid, []), problems)
        if pid in CASE_STUDIES:
            compare(f"{pid} home/case-study", home[pid], heads[pid], problems)

    for pid in home_fr:
        compare(f"{pid} FR home/catalog", home_fr[pid], catalog_fr.get(pid, []), problems)

    # --numbers: advisory. Do the two languages state the same quantities?
    # Advisory rather than a gate because translations legitimately differ —
    # EN "grades 1–6" against FR "les six années" is not a defect.
    if "--numbers" in argv:
        diffs = []
        for page, en_cards, fr_cards in (
            ("home", home, home_fr),
            ("catalog", catalog, catalog_fr),
        ):
            for pid, fields in en_cards.items():
                for i, (a, b) in enumerate(zip(fields, fr_cards.get(pid, []))):
                    na, nb = numbers(a), numbers(b)
                    if na != nb:
                        diffs.append(f"{page}/{pid} field{i}: EN-only {sorted(na - nb)} | FR-only {sorted(nb - na)}")
        if diffs:
            print("\n".join(diffs))
        else:
            print("EN/FR numbers agree in every card field")
        return 1 if problems else 0

    # --json PATH (or '-' for stdout): the machine interface other tools read.
    # Editing this shape breaks them, so it carries a schema number.
    # schema 2 keys by page as well as language: the catalogue cards and the
    # case-study heads carry sentences that exist nowhere else, and a consumer
    # that only sees the homepage copy is checking less than it thinks.
    if "--json" in argv:
        import json

        i = argv.index("--json")
        target = argv[i + 1] if len(argv) > i + 1 else "-"
        payload = {
            "schema": 2,
            "consistent": not problems,
            "problems": problems,
            "pages": {
                "home": {"en": home, "fr": home_fr},
                "catalog": {"en": catalog, "fr": catalog_fr},
                "case-study": {"en": heads},
            },
        }
        blob = json.dumps(payload, ensure_ascii=False, indent=1)
        if target == "-":
            print(blob)
        else:
            Path(target).write_text(blob + "\n", encoding="utf-8")
        return 1 if problems else 0

    if problems:
        print(f"{len(problems)} divergence(s) — the same claim is written more than once:\n")
        for p in problems:
            print("  " + p + "\n")
        return 1

    rows = sum(len(c) for langs in ({"en": home, "fr": home_fr}, {"en": catalog, "fr": catalog_fr}, {"en": heads}) for c in langs.values())
    print(f"claims consistent: {rows} rows — home {len(home)}×2, catalog {len(catalog)}×2, case-study {len(heads)}")
    return 0


if __name__ == "__main__":
    # Exit codes are part of the contract: 0 consistent, 1 divergence with a
    # valid payload, 2 the tool itself broke. A consumer must not read a
    # divergence (1) as a crash, nor a crash (2) as an empty pass.
    try:
        sys.exit(main())
    except Exception:  # noqa: BLE001 — reported, not swallowed
        import traceback

        traceback.print_exc()
        sys.exit(2)
