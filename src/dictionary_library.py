"""Dictionary-based library record management and demonstrations for Unit 2.

Covers the standard book record dictionary, nested catalogue dictionaries
keyed by book_id, and all eight required dictionary methods:
keys(), values(), items(), get(), update(), pop(), popitem(), and clear().
"""

from __future__ import annotations


def create_book_record(
    book_id: str,
    title: str,
    author: str,
    publisher: str,
    category: str,
    available: bool = True,
    price: float = 0.0,
    shelf_number: str = "A-01",
    isbn: tuple[str, str] | None = None,
    publication: tuple[int, str, str] | None = None,
) -> dict:
    """Build a standard key-value dictionary representing one complete book record."""
    record: dict = {
        "book_id": book_id.strip(),
        "title": title.strip(),
        "author": author.strip(),
        "publisher": publisher.strip(),
        "category": category.strip(),
        "available": bool(available),
        "price": round(float(price), 2),
        "shelf_number": shelf_number.strip(),
    }
    if isbn is not None:
        record["isbn"] = isbn
    if publication is not None:
        record["publication"] = publication
    return record


def add_book_to_catalogue(catalogue: dict[str, dict], book_record: dict) -> tuple[bool, str]:
    """Insert a book record into a nested dictionary keyed by book_id."""
    book_id = book_record["book_id"]
    if book_id in catalogue:
        return False, f"Book ID '{book_id}' already exists in catalogue."
    catalogue[book_id] = book_record
    return True, f"Book '{book_record['title']}' added to catalogue."


def get_book_field(book_record: dict, field: str, default=None):
    """Safely retrieve a field from a book dictionary using dict.get()."""
    return book_record.get(field, default)


def update_book_fields(
    catalogue: dict[str, dict],
    book_id: str,
    updates: dict,
) -> tuple[bool, str]:
    """Update one or more fields of a catalogue record using dict.update()."""
    if book_id not in catalogue:
        return False, "Book Not Found"
    catalogue[book_id].update(updates)
    return True, f"Book '{book_id}' updated successfully."


def remove_field_from_record(book_record: dict, field: str, default=None):
    """Remove and return a specific field from a book record using dict.pop()."""
    return book_record.pop(field, default)


def pop_last_field(book_record: dict) -> tuple | None:
    """Remove and return the last inserted (key, value) pair using dict.popitem()."""
    if not book_record:
        return None
    return book_record.popitem()


def clear_book_record(book_record: dict) -> dict:
    """Remove all fields from a book dictionary using dict.clear()."""
    book_record.clear()
    return book_record


def inspect_book_record(book_record: dict) -> dict:
    """Return keys(), values(), and items() views materialized as lists."""
    return {
        "keys": list(book_record.keys()),
        "values": list(book_record.values()),
        "items": list(book_record.items()),
    }


def borrow_from_catalogue(catalogue: dict[str, dict], book_id: str) -> tuple[bool, str]:
    """Mark a book as borrowed if it exists and is available."""
    record = catalogue.get(book_id)
    if record is None:
        return False, "Book Not Found"
    if not record.get("available", False):
        return False, f"Book '{record['title']}' is currently unavailable."
    record.update({"available": False})
    return True, f"Book '{record['title']}' issued successfully."


def return_to_catalogue(catalogue: dict[str, dict], book_id: str) -> tuple[bool, str]:
    """Mark a borrowed book as available again."""
    record = catalogue.get(book_id)
    if record is None:
        return False, "Book Not Found"
    if record.get("available", True):
        return False, f"Book '{record['title']}' is already marked available."
    record.update({"available": True})
    return True, f"Book '{record['title']}' returned successfully."


def withdraw_from_catalogue(catalogue: dict[str, dict], book_id: str) -> dict | None:
    """Permanently remove a book record from the nested catalogue via pop()."""
    return catalogue.pop(book_id, None)


def build_catalogue_summary_lines(catalogue: dict[str, dict]) -> list[str]:
    """Iterate through the nested catalogue using items() to build readable summary lines."""
    return [
        f"{book_id} -> {details['title']} ({details['author']}) "
        f"[{'Available' if details['available'] else 'Borrowed'}]"
        for book_id, details in catalogue.items()
    ]


def demonstrate_all_dictionary_methods() -> dict:
    """Exercise standard record creation, nested catalogue, and all 8 dict methods."""
    gatsby = create_book_record(
        book_id="B1042",
        title="The Great Gatsby",
        author="F. Scott Fitzgerald",
        publisher="Scribner",
        category="Fiction",
        available=True,
        price=12.99,
        shelf_number="A-14",
    )
    dune = create_book_record(
        book_id="B1043",
        title="Dune",
        author="Frank Herbert",
        publisher="Chilton Books",
        category="Sci-Fi",
        available=True,
        price=14.50,
        shelf_number="S-03",
    )

    catalogue: dict[str, dict] = {}
    add_book_to_catalogue(catalogue, gatsby)
    add_book_to_catalogue(catalogue, dune)

    # keys(), values(), items(), get()
    views = inspect_book_record(gatsby)
    safe_price = get_book_field(gatsby, "price", 0)
    missing_discount = get_book_field(gatsby, "discount", 0)

    # update()
    update_book_fields(catalogue, "B1042", {"available": False, "price": 11.99})

    # pop(), popitem(), clear() on a disposable copy so catalogue stays intact
    temp_record = dict(gatsby)
    popped_shelf = remove_field_from_record(temp_record, "shelf_number")
    popped_last_pair = pop_last_field(temp_record)
    clear_book_record(temp_record)

    summary_lines = build_catalogue_summary_lines(catalogue)

    return {
        "views": views,
        "get_existing_price": safe_price,
        "get_missing_default": missing_discount,
        "after_update_B1042": catalogue["B1042"],
        "popped_shelf": popped_shelf,
        "popitem_pair": popped_last_pair,
        "cleared_temp": temp_record,
        "catalogue_summary": summary_lines,
    }


def run_demo() -> None:
    """Print an interactive-friendly walkthrough of dictionary operations."""
    results = demonstrate_all_dictionary_methods()
    print("=== UNIT 2: DICTIONARY LIBRARY DEMONSTRATION ===")
    print("keys():", results["views"]["keys"])
    print("values():", results["views"]["values"])
    print("items():", results["views"]["items"])
    print("get('price', 0):", results["get_existing_price"])
    print("get('discount', 0):", results["get_missing_default"])
    print("After update():", results["after_update_B1042"])
    print("pop('shelf_number'):", results["popped_shelf"])
    print("popitem():", results["popitem_pair"])
    print("clear():", results["cleared_temp"])
    print("\n--- Nested Catalogue Summary (via items()) ---")
    for line in results["catalogue_summary"]:
        print(" ", line)


if __name__ == "__main__":
    run_demo()
