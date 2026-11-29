"""Set operations and duplicate-removal helpers for Unit 2.

Covers set() and {} creation, add(), remove(), discard(), union (|),
intersection (&), difference (-), membership testing (in), and de-duplication
of categories, authors, publishers, and library member IDs.
"""

from __future__ import annotations


def extract_unique_categories(books: list[dict]) -> set[str]:
    """Collect category values from every book record and convert to a set to remove repeats."""
    all_categories = [book["category"] for book in books if "category" in book]
    return set(all_categories)


def extract_unique_authors(books: list[dict]) -> set[str]:
    """Return the set of distinct authors across all book records."""
    return {book["author"] for book in books if "author" in book}


def extract_unique_publishers(books: list[dict]) -> set[str]:
    """Return the set of distinct publishers across all book records."""
    return {book["publisher"] for book in books if "publisher" in book}


def register_unique_member(member_ids: set[str], member_id: str) -> bool:
    """Add a member ID to the unique set; return False if already registered."""
    cleaned_id = member_id.strip().upper()
    if not cleaned_id or cleaned_id in member_ids:
        return False
    member_ids.add(cleaned_id)
    return True


def remove_category_strict(categories: set[str], category: str) -> set[str]:
    """Remove a category using set.remove() (raises KeyError if absent)."""
    categories.remove(category)
    return categories


def discard_category_safe(categories: set[str], category: str) -> set[str]:
    """Safely discard a category using set.discard() without raising KeyError."""
    categories.discard(category)
    return categories


def check_category_membership(categories: set[str], category: str) -> bool:
    """Test fast set membership using the 'in' operator."""
    return category in categories


def analyze_reader_groups(group_a: set[str], group_b: set[str]) -> dict:
    """Perform union, intersection, and difference using both operators and methods."""
    return {
        "union_operator": group_a | group_b,
        "union_method": group_a.union(group_b),
        "intersection_operator": group_a & group_b,
        "intersection_method": group_a.intersection(group_b),
        "difference_a_only_operator": group_a - group_b,
        "difference_a_only_method": group_a.difference(group_b),
        "difference_b_only_operator": group_b - group_a,
        "difference_b_only_method": group_b.difference(group_a),
    }


def demonstrate_all_set_operations() -> dict:
    """Exercise creation, add, remove, discard, union, intersection, difference, and dedup."""
    # Creation via set() and curly braces {}
    raw_categories = ["Fiction", "Sci-Fi", "Fiction", "History", "Sci-Fi"]
    unique_categories = set(raw_categories)
    empty_set = set()

    # add(), remove(), discard(), membership
    working = {"Fiction", "Sci-Fi", "History"}
    working.add("Programming")
    working.add("Fiction")  # duplicate ignored automatically
    has_fiction = check_category_membership(working, "Fiction")
    working.discard("NonExistent")  # safe, no error
    working.remove("History")       # removes existing element

    remove_missing_error = ""
    try:
        working.remove("History")
    except KeyError as exc:
        remove_missing_error = f"KeyError: {exc}"

    # Union, Intersection, Difference
    fiction_readers = {"Aisha", "Ben", "Chen"}
    scifi_readers = {"Ben", "Divya"}
    group_analysis = analyze_reader_groups(fiction_readers, scifi_readers)

    # Member ID deduplication
    member_ids: set[str] = {"M101", "M102"}
    added_new = register_unique_member(member_ids, "M103")
    added_dup = register_unique_member(member_ids, "M101")

    return {
        "empty_set_type": type(empty_set).__name__,
        "raw_categories": raw_categories,
        "deduplicated_categories": sorted(unique_categories),
        "after_add_discard_remove": sorted(working),
        "membership_fiction": has_fiction,
        "remove_missing_error": remove_missing_error,
        "reader_groups": {
            "fiction": sorted(fiction_readers),
            "scifi": sorted(scifi_readers),
            "union": sorted(group_analysis["union_operator"]),
            "intersection": sorted(group_analysis["intersection_operator"]),
            "only_fiction": sorted(group_analysis["difference_a_only_operator"]),
            "only_scifi": sorted(group_analysis["difference_b_only_operator"]),
        },
        "member_registration": {
            "added_M103": added_new,
            "duplicate_M101_blocked": not added_dup,
            "members": sorted(member_ids),
        },
    }


def run_demo() -> None:
    """Print an interactive-friendly walkthrough of set operations."""
    results = demonstrate_all_set_operations()
    print("=== UNIT 2: SET OPERATIONS DEMONSTRATION ===")
    print("Raw Categories List:", results["raw_categories"])
    print("Deduplicated Set:", results["deduplicated_categories"])
    print("After add/discard/remove:", results["after_add_discard_remove"])
    print("Membership ('Fiction' in set):", results["membership_fiction"])
    print("Strict remove() on missing item:", results["remove_missing_error"])
    print("Reader Groups Analysis:", results["reader_groups"])
    print("Member ID Deduplication:", results["member_registration"])


if __name__ == "__main__":
    run_demo()
