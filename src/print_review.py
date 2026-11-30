"""Apply source-verified corrections to complete spans of alignment rows."""

from collections.abc import Sequence
import unicodedata
from typing import Any

from src.phonetic_verifier import (
    CORE_HAN_VIET_DICT,
    count_han_chars,
    verify_han_phien_am_pair,
)


def find_phonetic_review_candidates(
    rows: Sequence[tuple[str, ...]], title_indices: Sequence[int]
) -> list[int]:
    """Flag substantial Hán–âm drift when the text or dictionary gives evidence."""
    titles = set(title_indices)
    candidates: list[int] = []
    for index, (han, reading, _, _) in enumerate(rows):
        if index in titles or not reading or "[MASK]" in han:
            continue
        check = verify_han_phien_am_pair(han, reading, custom_dict=CORE_HAN_VIET_DICT)
        chars = check["char_count"]
        syllables = check["syllable_count"]
        if chars < 4 or not syllables:
            continue
        if abs(chars - syllables) >= max(3, 0.25 * chars):
            candidates.append(index + 1)
        elif check["length_match"]:
            known = sum(ch in CORE_HAN_VIET_DICT for ch in count_han_chars(han))
            if known >= 4 and len(check["phonetic_mismatches"]) >= max(3, 0.6 * known):
                candidates.append(index + 1)
    return candidates


def apply_print_reviews(
    rows: list[tuple[str, ...]],
    title_indices: Sequence[int],
    reviews: Sequence[dict[str, Any]],
    *,
    reviewed_body_indices: list[int] | None = None,
) -> tuple[list[tuple[str, ...]], list[int]]:
    """Match contiguous Hán anchors and translate title indices after edits."""
    titles = set(title_indices)
    locations: dict[str, list[int]] = {}
    for index, row in enumerate(rows):
        locations.setdefault(row[0], []).append(index)

    spans: dict[int, tuple[int, list[tuple[str, ...]], list[int]]] = {}
    for review in reviews:
        work = review["work"]
        expected = review["expected_han"]
        expected_titles = review.get("expected_titles", [])
        replacement = [tuple(row) for row in review["rows"]]
        added_titles = review.get("replacement_titles", [])
        if sorted(set(added_titles)) != added_titles or any(
            i < 0 or i >= len(replacement) for i in added_titles
        ):
            raise ValueError(f"Invalid title positions: {work}")
        if not expected or not replacement or any(
            len(row) != 4
            or not row[0].strip()
            or not any(cell.strip() for cell in row[1:])
            or any(
                cell != unicodedata.normalize("NFC", cell) or any(c in cell for c in "\t\r\n")
                for cell in row
            )
            for row in replacement
        ):
            raise ValueError(f"Invalid reviewed rows: {work}")

        matches = [
            start
            for start in locations.get(expected[0], [])
            if [row[0] for row in rows[start : start + len(expected)]] == expected
            and [i - start for i in range(start, start + len(expected)) if i in titles]
            == expected_titles
        ]
        if len(matches) != 1:
            raise ValueError(f"Expected one Hán span for {work}, found {len(matches)}")
        start = matches[0]
        if start in spans:
            raise ValueError(f"Duplicate reviewed span: {work}")
        spans[start] = (start + len(expected), replacement, added_titles)

    output: list[tuple[str, ...]] = []
    new_titles: list[int] = []
    reviewed: list[int] = []
    start = 0
    for index, (end, replacement, added_titles) in sorted(spans.items()):
        if index < start:
            raise ValueError("Reviewed spans overlap")
        new_titles.extend(len(output) + i - start for i in sorted(titles) if start <= i < index)
        output.extend(rows[start:index])
        new_titles.extend(len(output) + i for i in added_titles)
        reviewed.extend(len(output) + i for i in range(len(replacement)) if i not in added_titles)
        output.extend(replacement)
        start = end
    new_titles.extend(len(output) + i - start for i in sorted(titles) if i >= start)
    output.extend(rows[start:])
    if reviewed_body_indices is not None:
        reviewed_body_indices.extend(reviewed)
    return output, new_titles
