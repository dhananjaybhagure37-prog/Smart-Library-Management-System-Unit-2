"""String processing utilities and demonstrations for Unit 2.

Covers string creation (single, double, triple quotes), indexing, slicing,
concatenation, f-strings, escape characters, string immutability, all twelve
required string methods, and the six practical library string tasks.
"""

from __future__ import annotations


def clean_text_field(text: str) -> str:
    """Strip outer whitespace and collapse repeated internal spaces."""
    if not isinstance(text, str):
        raise TypeError("Expected a string value for text normalization.")
    return " ".join(text.strip().split())


def normalize_title(title: str) -> str:
    """Clean extra spaces and convert a book title to title case."""
    cleaned = clean_text_field(title)
    return cleaned.title()


def validate_isbn(isbn: str) -> bool:
    """Validate an ISBN-13 string by stripping hyphens and checking 13 digits."""
    if not isinstance(isbn, str):
        return False
    digits_only = isbn.strip().replace("-", "").replace(" ", "")
    return digits_only.isdigit() and len(digits_only) == 13


def split_isbn_parts(isbn: str) -> tuple[str, str]:
    """Split a valid ISBN-13 string into an immutable (prefix, code) tuple."""
    if not validate_isbn(isbn):
        raise ValueError(f"Invalid ISBN-13 string: {isbn!r}")
    digits_only = isbn.strip().replace("-", "").replace(" ", "")
    return (digits_only[:3], digits_only[3:])


def search_keyword_in_titles(titles: list[str], keyword: str) -> list[str]:
    """Return all titles containing the given keyword (case-insensitive)."""
    cleaned_keyword = clean_text_field(keyword).lower()
    if not cleaned_keyword:
        return []
    return [title for title in titles if title.lower().find(cleaned_keyword) != -1]


def count_substring_occurrences(text: str, substring: str) -> int:
    """Count non-overlapping case-insensitive occurrences of a substring."""
    if not substring:
        return 0
    return text.lower().count(substring.lower())


def count_word_in_report(report_text: str, word: str) -> int:
    """Count exact whole-word occurrences in a report (case-insensitive)."""
    target = clean_text_field(word).lower()
    if not target:
        return 0
    cleaned_tokens = [
        token.strip(".,:;!?()[]{}\"'")
        for token in report_text.lower().split()
    ]
    return cleaned_tokens.count(target)


def format_library_report(books: list[dict]) -> str:
    """Format a readable library inventory report using f-strings and join()."""
    header = "Book ID\t|\tTitle\t|\tAuthor\t|\tStatus"
    divider = "-" * 72
    if not books:
        return "\n".join([header, divider, "No book records available."])

    rows = [
        (
            f"{book['book_id']}\t|\t{book['title']}\t|\t"
            f"{book['author']}\t|\t"
            f"{'Available' if book.get('available', True) else 'Borrowed'}"
        )
        for book in books
    ]
    return "\n".join([header, divider, *rows])


def demonstrate_string_immutability(sample: str = "Dune") -> dict:
    """Prove strings are immutable: item assignment raises TypeError and methods create new objects."""
    original_id = id(sample)
    upper_copy = sample.upper()
    new_id = id(upper_copy)

    error_message = ""
    try:
        sample[0] = "J"  # type: ignore[index]
    except TypeError as exc:
        error_message = str(exc)

    return {
        "original": sample,
        "original_id": original_id,
        "upper_copy": upper_copy,
        "new_id": new_id,
        "distinct_objects": original_id != new_id,
        "mutation_error": error_message,
    }


def demonstrate_all_string_methods() -> dict:
    """Exercise string creation, indexing, slicing, formatting, and all 12 methods."""
    single_quoted = '1984'
    double_quoted = "The Great Gatsby"
    triple_quoted = """Smart Library\n\tUnit 2 Report"""

    first_char = double_quoted[0]
    last_char = double_quoted[-1]
    sliced_word = double_quoted[4:9]

    author = "F. Scott Fitzgerald"
    concatenated = double_quoted + " - " + author
    formatted_line = f"{double_quoted} by {author}"

    raw_title = "  the great gatsby  "
    stripped = raw_title.strip()
    csv_categories = "Fiction,Sci-Fi,Programming"
    split_items = csv_categories.split(",")
    joined_items = " | ".join(split_items)

    return {
        "creation": {
            "single": single_quoted,
            "double": double_quoted,
            "triple": triple_quoted,
        },
        "indexing_and_slicing": {
            "first_char": first_char,
            "last_char": last_char,
            "slice_4_9": sliced_word,
        },
        "concatenation_and_fstring": {
            "concatenated": concatenated,
            "f_string": formatted_line,
        },
        "methods": {
            "upper": "dune".upper(),
            "lower": "DUNE".lower(),
            "title": stripped.title(),
            "capitalize": "dune".capitalize(),
            "strip": stripped,
            "split": split_items,
            "join": joined_items,
            "replace": "Dune".replace("u", "o"),
            "find": "library".find("brar"),
            "count": "banana".count("a"),
            "startswith": single_quoted.startswith("19"),
            "endswith": "Emma.pdf".endswith(".pdf"),
        },
        "immutability": demonstrate_string_immutability("Dune"),
        "practical_tasks": {
            "normalized_title": normalize_title("  python   crash course  "),
            "isbn_valid_true": validate_isbn("978-0-13-468599-1"),
            "isbn_valid_false": validate_isbn("978-123"),
            "keyword_search": search_keyword_in_titles(
                ["Python Crash Course", "Clean Code", "Fluent Python"],
                "python",
            ),
            "word_count": count_word_in_report(
                "Python library books teach Python logic and clean code.",
                "Python",
            ),
        },
    }


def run_demo() -> None:
    """Print an interactive-friendly walkthrough of string operations."""
    results = demonstrate_all_string_methods()
    print("=== UNIT 2: STRING PROCESSING DEMONSTRATION ===")
    print("Indexing & Slicing:", results["indexing_and_slicing"])
    print("Concatenation & f-string:", results["concatenation_and_fstring"])
    print("\n--- All 12 Required String Methods ---")
    for method_name, value in results["methods"].items():
        print(f"  {method_name:<12} -> {value!r}")
    print("\n--- Immutability Check ---")
    print(" ", results["immutability"])
    print("\n--- Practical Library String Tasks ---")
    for task_name, value in results["practical_tasks"].items():
        print(f"  {task_name:<18} -> {value!r}")


if __name__ == "__main__":
    run_demo()
