"""List management utilities and demonstrations for Unit 2.

Covers list creation, positive/negative indexing, traversal, nested lists,
in-place element updates, all ten required list methods, and list comprehensions.
"""

from __future__ import annotations


def create_inventory_list(initial_titles: list[str] | None = None) -> list[str]:
    """Create a fresh list of book titles."""
    return list(initial_titles) if initial_titles is not None else []


def add_title_to_inventory(
    inventory: list[str],
    title: str,
    position: int | None = None,
) -> list[str]:
    """Append a title to the end or insert it at a specific index."""
    if position is None:
        inventory.append(title)
    else:
        inventory.insert(position, title)
    return inventory


def merge_title_batches(inventory: list[str], new_titles: list[str]) -> list[str]:
    """Extend an inventory list with all titles from another list."""
    inventory.extend(new_titles)
    return inventory


def remove_title_from_inventory(inventory: list[str], title: str) -> bool:
    """Remove the first matching title if present; return whether removal occurred."""
    if title not in inventory:
        return False
    inventory.remove(title)
    return True


def pop_title_at(inventory: list[str], index: int = -1) -> str | None:
    """Pop and return the title at index, or None if the list is empty or index invalid."""
    if not inventory:
        return None
    if index < -len(inventory) or index >= len(inventory):
        return None
    return inventory.pop(index)


def clear_inventory(inventory: list[str]) -> list[str]:
    """Remove all elements from the inventory list in place."""
    inventory.clear()
    return inventory


def find_title_position(inventory: list[str], title: str) -> int:
    """Return the index of title in inventory, or -1 if absent."""
    if title not in inventory:
        return -1
    return inventory.index(title)


def count_title_occurrences(inventory: list[str], title: str) -> int:
    """Count how many times title appears in inventory."""
    return inventory.count(title)


def sort_titles_in_place(titles: list[str], reverse: bool = False) -> list[str]:
    """Sort titles alphabetically in place using list.sort()."""
    titles.sort(key=str.lower, reverse=reverse)
    return titles


def reverse_titles_in_place(titles: list[str]) -> list[str]:
    """Reverse the order of elements in place using list.reverse()."""
    titles.reverse()
    return titles


def traverse_inventory(inventory: list[str]) -> list[str]:
    """Traverse the list using a for loop and produce numbered shelf lines."""
    lines: list[str] = []
    for position, title in enumerate(inventory, start=1):
        lines.append(f"{position}. {title}")
    return lines


def build_nested_book_pairs(books: list[dict]) -> list[list[str]]:
    """Create a nested list of [title, author] pairs from book records."""
    return [[book["title"], book["author"]] for book in books]


def filter_long_titles(titles: list[str], min_length: int = 5) -> list[str]:
    """Use a list comprehension to return titles strictly longer than min_length."""
    return [title for title in titles if len(title) > min_length]


def extract_authors_list(books: list[dict]) -> list[str]:
    """Use a list comprehension to collect all author names from book records."""
    return [book["author"] for book in books]


def split_available_and_borrowed_titles(
    books: list[dict],
) -> tuple[list[str], list[str]]:
    """Build distinct lists of available and borrowed book titles."""
    available = [book["title"] for book in books if book.get("available", True)]
    borrowed = [book["title"] for book in books if not book.get("available", True)]
    return available, borrowed


def demonstrate_all_list_methods() -> dict:
    """Exercise indexing, traversal, nested lists, comprehensions, and all 10 methods."""
    books = ["1984", "Dune", "Emma"]
    first_item = books[0]
    last_item = books[-1]

    # Modify an element in place by index
    editable = list(books)
    editable[1] = "Dune Messiah"

    # Method demonstrations
    working = ["1984", "Dune", "Emma"]
    working.append("Atomic Habits")
    working.insert(0, "Brave New World")
    working.extend(["Clean Code", "Dune"])

    dune_index = working.index("Dune")
    dune_count = working.count("Dune")

    working.remove("Dune")
    popped_first = working.pop(0)

    sorted_copy = list(working)
    sorted_copy.sort(key=str.lower)

    reversed_copy = list(sorted_copy)
    reversed_copy.reverse()

    cleared_demo = list(working)
    cleared_demo.clear()

    # Nested list and list comprehension
    nested_pairs = [
        ["The Great Gatsby", "F. Scott Fitzgerald"],
        ["Dune", "Frank Herbert"],
        ["1984", "George Orwell"],
    ]
    long_titles = filter_long_titles(["1984", "Atomic Habits", "Dune", "Emma"], min_length=4)

    return {
        "indexing": {"first": first_item, "last": last_item, "updated_in_place": editable},
        "methods": {
            "after_append_insert_extend_remove_pop": working,
            "index_of_Dune": dune_index,
            "count_of_Dune": dune_count,
            "popped_first": popped_first,
            "sorted": sorted_copy,
            "reversed": reversed_copy,
            "cleared": cleared_demo,
        },
        "traversal": traverse_inventory(sorted_copy),
        "nested_pairs": nested_pairs,
        "list_comprehension_long_titles": long_titles,
    }


def run_demo() -> None:
    """Print an interactive-friendly walkthrough of list operations."""
    results = demonstrate_all_list_methods()
    print("=== UNIT 2: LIST MANAGEMENT DEMONSTRATION ===")
    print("Indexing & In-Place Update:", results["indexing"])
    print("\n--- All 10 Required List Methods ---")
    for name, value in results["methods"].items():
        print(f"  {name}: {value!r}")
    print("\n--- Traversal Output ---")
    for line in results["traversal"]:
        print(" ", line)
    print("\nNested [Title, Author] Pairs:", results["nested_pairs"])
    print("List Comprehension (len > 4):", results["list_comprehension_long_titles"])


if __name__ == "__main__":
    run_demo()
