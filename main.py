"""CLI Entry Point for Smart Library Management System - Unit 2.

Supports:
  python main.py          -> Interactive menu-driven library console
  python main.py --demo   -> Non-interactive full demo + report generation
  python main.py --demos  -> Run all 5 standalone data structure demos
"""

from __future__ import annotations

import argparse
from pathlib import Path

from src import (
    dictionary_library,
    list_operations,
    set_operations,
    string_operations,
    tuple_operations,
)
from src.library_system import SmartLibrarySystem

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_BOOKS_FILE = BASE_DIR / "data" / "books_sample.json"
DEFAULT_READERS_FILE = BASE_DIR / "data" / "readers_sample.json"
DEFAULT_REPORT_FILE = BASE_DIR / "reports" / "library_unit2_report.txt"


def create_preloaded_system() -> SmartLibrarySystem:
    """Instantiate SmartLibrarySystem and preload Unit 2 sample datasets."""
    system = SmartLibrarySystem()
    if DEFAULT_BOOKS_FILE.exists():
        system.load_sample_data(DEFAULT_BOOKS_FILE, DEFAULT_READERS_FILE)
    return system


def run_all_structure_demos() -> None:
    """Run all five Unit 2 data structure demonstration modules sequentially."""
    string_operations.run_demo()
    print()
    list_operations.run_demo()
    print()
    tuple_operations.run_demo()
    print()
    set_operations.run_demo()
    print()
    dictionary_library.run_demo()


def run_non_interactive_demo(save_report: bool = True) -> str:
    """Execute a complete end-to-end demonstration of all Unit 2 features."""
    system = create_preloaded_system()
    print("=== SMART LIBRARY MANAGEMENT SYSTEM - UNIT 2 (--demo) ===")
    print(f"Preloaded {len(system.books)} books and {len(system.member_ids)} unique members.\n")

    # 1. Add a new book
    ok, msg = system.add_book(
        book_id="B1099",
        title="  fluent   python ",
        author="Luciano Ramalho",
        category="Programming",
        isbn="978-1-49-205635-5",
        price=54.99,
        publisher="O'Reilly Media",
        shelf_number="P-08",
        publication=(2022, "2nd Edition", "O'Reilly Media"),
    )
    print("1. Add Book:", ok, "->", msg)

    # 2. Search by title
    matches = system.search_by_title("python")
    print("2. Search Title ('python'):", [f"{b['book_id']}: {b['title']}" for b in matches])

    # 3. Update book details
    ok_upd, msg_upd = system.update_book_details("B1099", price=49.50, shelf_number="P-09")
    print("3. Update Book (B1099):", ok_upd, "->", msg_upd)

    # 4. Remove duplicate categories
    unique_cats = sorted(system.remove_duplicate_categories())
    print("4. Unique Categories (Set):", unique_cats)

    # 5. Count available books
    print("5. Available Books Count:", system.count_available_books())

    # 6. Find books by author
    orwell_books = system.find_books_by_author("George Orwell")
    print("6. Books by 'George Orwell':", [b["title"] for b in orwell_books])

    # 7. Sort books alphabetically
    print("7. Sorted Titles (first 5):", system.get_sorted_titles()[:5])

    # 8. Reader sets intersection/union/difference & tuple fine
    genre_cmp = system.analyze_genre_readers("Fiction", "Sci-Fi")
    print("8. Readers in both Fiction & Sci-Fi:", sorted(genre_cmp["intersection_operator"]))
    print("9. Late Fine for 4 overdue days (Tuple config):", f"${system.calculate_overdue_fine(4):.2f}")

    report_text = system.generate_full_report()
    if save_report:
        DEFAULT_REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
        DEFAULT_REPORT_FILE.write_text(report_text, encoding="utf-8")
        print(f"\nFull report exported to: {DEFAULT_REPORT_FILE}")

    return report_text


def display_menu() -> None:
    """Display the interactive Unit 2 Smart Library menu."""
    print("\n===== SMART LIBRARY MANAGEMENT SYSTEM (UNIT 2) =====")
    print("1. Display All Books")
    print("2. Add a New Book")
    print("3. Search Books by Title")
    print("4. Update Book Details")
    print("5. Remove Duplicate Categories (Set)")
    print("6. Count Available Books")
    print("7. Find Books by Author")
    print("8. Sort Books Alphabetically")
    print("9. Borrow / Return a Book")
    print("10. Organize Books by Genre")
    print("11. Analyze Reader Genre Sets (Union/Intersection/Difference)")
    print("12. Run All 5 Data Structure Demos")
    print("13. Generate Full Library Report")
    print("0. Exit")


def _handle_add_book(system: SmartLibrarySystem) -> None:
    book_id = input("Book ID (e.g. B1020): ")
    title = input("Title: ")
    author = input("Author: ")
    category = input("Category: ")
    publisher = input("Publisher: ")
    isbn = input("ISBN-13 (e.g. 978-0-13-468599-1): ")
    shelf = input("Shelf Number (e.g. A-14): ")
    price_raw = input("Price: ")
    _, msg = system.add_book(
        book_id=book_id,
        title=title,
        author=author,
        category=category,
        isbn=isbn,
        price=price_raw,  # type: ignore[arg-type]
        publisher=publisher,
        shelf_number=shelf,
    )
    print(msg)


def _handle_update_book(system: SmartLibrarySystem) -> None:
    book_id = input("Enter Book ID to update: ")
    record = system.search_by_id(book_id)
    if not record:
        print("Book Not Found")
        return
    print("Current record:", record)
    field = input("Field to update (title/author/publisher/category/price/shelf_number): ").strip().lower()
    new_val = input(f"New value for '{field}': ")
    _, msg = system.update_book_details(book_id, **{field: new_val})
    print(msg)


def run_interactive() -> None:
    """Run the interactive menu loop."""
    system = create_preloaded_system()
    print(f"Loaded {len(system.books)} sample books from {DEFAULT_BOOKS_FILE.name}.")

    while True:
        display_menu()
        choice = input("Select an option (0-13): ").strip()

        if choice == "1":
            print(system.display_books())
        elif choice == "2":
            _handle_add_book(system)
        elif choice == "3":
            query = input("Enter book title keyword: ")
            matches = system.search_by_title(query)
            print(system.display_books(matches) if matches else "Book Not Found")
        elif choice == "4":
            _handle_update_book(system)
        elif choice == "5":
            print("Unique Categories:", sorted(system.remove_duplicate_categories()))
        elif choice == "6":
            summary = system.get_availability_summary()
            print(
                f"Available Books: {summary['available_count']} / {summary['total_books']} "
                f"(Borrowed: {summary['borrowed_count']})"
            )
        elif choice == "7":
            author = input("Enter author name: ")
            matches = system.find_books_by_author(author)
            print(
                system.display_books(matches)
                if matches
                else "No books found for this author"
            )
        elif choice == "8":
            sorted_books = system.sort_books_alphabetically()
            print(system.display_books(sorted_books))
        elif choice == "9":
            action = input("Type 'b' to borrow or 'r' to return: ").strip().lower()
            book_id = input("Enter Book ID: ")
            if action == "b":
                member_id = input("Enter Member ID (optional): ").strip() or None
                _, msg = system.borrow_book(book_id, member_id)
            elif action == "r":
                _, msg = system.return_book(book_id)
            else:
                msg = "Invalid borrow/return action."
            print(msg)
        elif choice == "10":
            grouped = system.organize_books_by_genre()
            for genre, records in grouped.items():
                print(f"\n[{genre}] ({len(records)} books)")
                for rec in records:
                    print(f"  - {rec['book_id']}: {rec['title']} by {rec['author']}")
        elif choice == "11":
            g1 = input("First genre (e.g. Fiction): ")
            g2 = input("Second genre (e.g. Sci-Fi): ")
            analysis = system.analyze_genre_readers(g1, g2)
            print("Union:", sorted(analysis["union_operator"]))
            print("Intersection:", sorted(analysis["intersection_operator"]))
            print(f"Only {g1}:", sorted(analysis["difference_a_only_operator"]))
            print(f"Only {g2}:", sorted(analysis["difference_b_only_operator"]))
        elif choice == "12":
            run_all_structure_demos()
        elif choice == "13":
            print(system.generate_full_report())
        elif choice == "0":
            print("Exiting Smart Library Management System - Unit 2. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number between 0 and 13.")


def main() -> None:
    """Parse CLI arguments and launch the requested mode."""
    parser = argparse.ArgumentParser(
        description="Smart Library Management System - Unit 2"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a non-interactive end-to-end demonstration and export report.",
    )
    parser.add_argument(
        "--demos",
        action="store_true",
        help="Run all five standalone data structure demonstrations.",
    )
    args = parser.parse_args()

    if args.demo:
        run_non_interactive_demo(save_report=True)
    elif args.demos:
        run_all_structure_demos()
    else:
        run_interactive()


if __name__ == "__main__":
    main()
