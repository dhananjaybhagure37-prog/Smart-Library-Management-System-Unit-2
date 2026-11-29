"""Tuple demonstrations and immutable library metadata helpers for Unit 2.

Covers tuple creation, packing, unpacking, nested tuples, count(), index(),
immutability proof, ISBN tuples, publication records, and library configuration constants.
"""

from __future__ import annotations

# Constant library configuration: (fine_per_day_usd, loan_period_days, max_books_per_member)
LIBRARY_CONFIG: tuple[float, int, int] = (5.0, 14, 3)


def create_isbn_tuple(prefix: str, code: str) -> tuple[str, str]:
    """Pack ISBN prefix and registration code into an immutable tuple."""
    return (prefix.strip(), code.strip())


def unpack_isbn_tuple(isbn_tuple: tuple[str, str]) -> tuple[str, str]:
    """Unpack an ISBN tuple into (prefix, code)."""
    prefix, code = isbn_tuple
    return prefix, code


def create_publication_tuple(
    year: int,
    edition: str,
    publisher: str,
) -> tuple[int, str, str]:
    """Pack fixed publication details into a tuple."""
    return (year, edition.strip(), publisher.strip())


def create_nested_book_metadata(
    isbn_tuple: tuple[str, str],
    publication_tuple: tuple[int, str, str],
) -> tuple[tuple[str, str], tuple[int, str, str]]:
    """Combine ISBN and publication tuples into one nested tuple."""
    return (isbn_tuple, publication_tuple)


def unpack_nested_book_metadata(
    nested: tuple[tuple[str, str], tuple[int, str, str]],
) -> dict:
    """Unpack a nested metadata tuple into a readable dictionary."""
    (prefix, code), (year, edition, publisher) = nested
    return {
        "isbn_prefix": prefix,
        "isbn_code": code,
        "year": year,
        "edition": edition,
        "publisher": publisher,
    }


def calculate_late_fine(
    days_overdue: int,
    config: tuple[float, int, int] = LIBRARY_CONFIG,
) -> float:
    """Calculate overdue fine by unpacking immutable configuration constants."""
    if days_overdue <= 0:
        return 0.0
    fine_per_day, _loan_days, _max_books = config
    return round(days_overdue * fine_per_day, 2)


def inspect_tuple_methods(sample: tuple, target) -> dict:
    """Demonstrate the two tuple methods: count() and index()."""
    occurrences = sample.count(target)
    position = sample.index(target) if target in sample else -1
    return {"sample": sample, "target": target, "count": occurrences, "index": position}


def demonstrate_tuple_immutability(
    isbn_tuple: tuple[str, str] = ("978", "0134685991"),
) -> dict:
    """Prove tuples are immutable by catching TypeError on item reassignment."""
    before = isbn_tuple
    error_message = ""
    try:
        isbn_tuple[0] = "979"  # type: ignore[index]
    except TypeError as exc:
        error_message = str(exc)

    return {
        "tuple": isbn_tuple,
        "unchanged": isbn_tuple == before and bool(error_message),
        "mutation_error": error_message,
    }


def demonstrate_all_tuple_features() -> dict:
    """Exercise creation, packing, unpacking, nested tuples, methods, and immutability."""
    # Packing without parentheses and with parentheses
    packed_codes = "A-14", "B-02", "A-14"
    single_element_tuple = ("Fiction",)
    isbn = create_isbn_tuple("978", "0134685991")
    prefix, code = unpack_isbn_tuple(isbn)

    publication = create_publication_tuple(2020, "3rd Edition", "Pearson")
    year, edition, publisher = publication

    nested = create_nested_book_metadata(isbn, publication)
    unpacked_nested = unpack_nested_book_metadata(nested)

    fine_per_day, loan_days, max_books = LIBRARY_CONFIG

    return {
        "creation_and_packing": {
            "packed_codes": packed_codes,
            "single_element_tuple": single_element_tuple,
            "isbn_tuple": isbn,
        },
        "unpacking": {
            "prefix": prefix,
            "code": code,
            "year": year,
            "edition": edition,
            "publisher": publisher,
        },
        "nested_tuple": nested,
        "unpacked_nested": unpacked_nested,
        "methods": inspect_tuple_methods(packed_codes, "A-14"),
        "immutability": demonstrate_tuple_immutability(isbn),
        "config_constants": {
            "fine_per_day": fine_per_day,
            "loan_days": loan_days,
            "max_books": max_books,
            "sample_3_days_fine": calculate_late_fine(3),
        },
    }


def run_demo() -> None:
    """Print an interactive-friendly walkthrough of tuple operations."""
    results = demonstrate_all_tuple_features()
    print("=== UNIT 2: TUPLE OPERATIONS DEMONSTRATION ===")
    print("Creation & Packing:", results["creation_and_packing"])
    print("Unpacking:", results["unpacking"])
    print("Nested Tuple:", results["nested_tuple"])
    print("Unpacked Nested:", results["unpacked_nested"])
    print("Tuple Methods (count & index):", results["methods"])
    print("Immutability Check:", results["immutability"])
    print("Library Config Constants:", results["config_constants"])


if __name__ == "__main__":
    run_demo()
