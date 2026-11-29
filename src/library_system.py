"""Integrated Smart Library Management System for Unit 2.

Combines Python's five built-in data structures into one unified application:
- Strings: normalized titles, authors, ISBN validation, formatted reports
- Lists: master book inventory, available/borrowed title lists, comprehensions
- Tuples: immutable ISBN pairs, publication details, and library fine settings
- Sets: deduplicated categories, authors, publishers, members, reader groups
- Dictionaries: full key-value book records and O(1) nested catalogue lookup
"""

from __future__ import annotations

import json
from pathlib import Path

from src.dictionary_library import (
    add_book_to_catalogue,
    borrow_from_catalogue,
    create_book_record,
    return_to_catalogue,
    update_book_fields,
    withdraw_from_catalogue,
)
from src.list_operations import (
    build_nested_book_pairs,
    sort_titles_in_place,
    split_available_and_borrowed_titles,
)
from src.set_operations import (
    analyze_reader_groups,
    extract_unique_authors,
    extract_unique_categories,
    extract_unique_publishers,
    register_unique_member,
)
from src.string_operations import (
    clean_text_field,
    format_library_report,
    normalize_title,
    split_isbn_parts,
    validate_isbn,
)
from src.tuple_operations import (
    LIBRARY_CONFIG,
    calculate_late_fine,
    create_isbn_tuple,
    create_publication_tuple,
)

UPDATABLE_FIELDS = frozenset(
    {"title", "author", "publisher", "category", "available", "price", "shelf_number"}
)


class SmartLibrarySystem:
    """Collection-driven Smart Library Management System."""

    def __init__(self, config: tuple[float, int, int] = LIBRARY_CONFIG) -> None:
        self.books: list[dict] = []
        self.catalogue: dict[str, dict] = {}
        self.available_titles: list[str] = []
        self.borrowed_titles: list[str] = []
        self.member_ids: set[str] = set()
        self.reader_groups: dict[str, set[str]] = {}
        self.config: tuple[float, int, int] = config

    def _sync_availability_lists(self) -> None:
        """Synchronize derived available and borrowed title lists from master records."""
        self.available_titles, self.borrowed_titles = split_available_and_borrowed_titles(
            self.books
        )

    @staticmethod
    def _coerce_isbn_tuple(isbn: str | tuple[str, str] | list[str]) -> tuple[str, str]:
        """Validate and convert an ISBN input into an immutable (prefix, code) tuple."""
        if isinstance(isbn, str):
            return split_isbn_parts(isbn)
        if isinstance(isbn, (tuple, list)) and len(isbn) == 2:
            joined = f"{str(isbn[0]).strip()}-{str(isbn[1]).strip()}"
            if not validate_isbn(joined):
                raise ValueError(f"Invalid ISBN-13 components: {isbn!r}")
            return create_isbn_tuple(str(isbn[0]), str(isbn[1]))
        raise ValueError(f"ISBN must be an ISBN-13 string or 2-item tuple, got {isbn!r}")

    @staticmethod
    def _coerce_publication_tuple(
        publication: tuple[int, str, str] | list | None,
        publisher: str,
    ) -> tuple[int, str, str]:
        """Validate or build an immutable (year, edition, publisher) tuple."""
        if publication is None:
            return create_publication_tuple(2024, "1st Edition", publisher)
        if isinstance(publication, (tuple, list)) and len(publication) == 3:
            year = int(publication[0])
            if year <= 0:
                raise ValueError("Publication year must be a positive integer.")
            return create_publication_tuple(year, str(publication[1]), str(publication[2]))
        raise ValueError("Publication must be a 3-element tuple: (year, edition, publisher).")

    def add_book(
        self,
        book_id: str,
        title: str,
        author: str,
        category: str,
        isbn: str | tuple[str, str] | list[str],
        price: float,
        publisher: str = "Independent Press",
        shelf_number: str = "G-01",
        publication: tuple[int, str, str] | list | None = None,
        available: bool = True,
    ) -> tuple[bool, str]:
        """Validate inputs, normalize strings, and add a complete book record."""
        norm_id = clean_text_field(book_id).upper() if isinstance(book_id, str) else ""
        if not norm_id:
            return False, "Error: Book ID cannot be empty."
        if norm_id in self.catalogue:
            return False, f"Book already exists with ID '{norm_id}'."

        norm_title = normalize_title(title) if isinstance(title, str) else ""
        norm_author = clean_text_field(author) if isinstance(author, str) else ""
        norm_category = normalize_title(category) if isinstance(category, str) else ""
        norm_publisher = clean_text_field(publisher) if isinstance(publisher, str) else ""
        norm_shelf = clean_text_field(shelf_number).upper() if isinstance(shelf_number, str) else "G-01"

        if not norm_title or not norm_author or not norm_category:
            return False, "Error: Title, author, and category are required."
        if not norm_publisher:
            norm_publisher = "Independent Press"

        try:
            numeric_price = round(float(price), 2)
        except (TypeError, ValueError):
            return False, "Error: Price must be a valid number."
        if numeric_price < 0:
            return False, "Error: Price cannot be negative."

        try:
            isbn_tuple = self._coerce_isbn_tuple(isbn)
            pub_tuple = self._coerce_publication_tuple(publication, norm_publisher)
        except (TypeError, ValueError) as exc:
            return False, f"Error: {exc}"

        record = create_book_record(
            book_id=norm_id,
            title=norm_title,
            author=norm_author,
            publisher=norm_publisher,
            category=norm_category,
            available=available,
            price=numeric_price,
            shelf_number=norm_shelf or "G-01",
            isbn=isbn_tuple,
            publication=pub_tuple,
        )

        add_book_to_catalogue(self.catalogue, record)
        self.books.append(record)
        self._sync_availability_lists()
        return True, f"Book '{norm_title}' ({norm_id}) added successfully."

    def search_by_id(self, book_id: str) -> dict | None:
        """Find a single book record by exact Book ID using O(1) dictionary lookup."""
        if not isinstance(book_id, str):
            return None
        return self.catalogue.get(clean_text_field(book_id).upper())

    def search_by_title(self, query: str, exact: bool = False) -> list[dict]:
        """Search books by title (case-insensitive exact or substring match)."""
        if not isinstance(query, str):
            return []
        cleaned = clean_text_field(query).lower()
        if not cleaned:
            return []
        if exact:
            return [book for book in self.books if book["title"].lower() == cleaned]
        return [book for book in self.books if cleaned in book["title"].lower()]

    def update_book_details(self, book_id: str, **updates) -> tuple[bool, str]:
        """Update one or more fields of an existing book record."""
        norm_id = clean_text_field(book_id).upper() if isinstance(book_id, str) else ""
        if norm_id not in self.catalogue:
            return False, "Book Not Found"
        if not updates:
            return False, "Error: No fields specified for update."

        sanitized: dict = {}
        for field, value in updates.items():
            if field not in UPDATABLE_FIELDS:
                return False, f"Error: Field '{field}' cannot be updated."
            if field in {"title", "category"}:
                text = normalize_title(str(value))
                if not text:
                    return False, f"Error: '{field}' cannot be empty."
                sanitized[field] = text
            elif field in {"author", "publisher", "shelf_number"}:
                text = clean_text_field(str(value))
                if not text:
                    return False, f"Error: '{field}' cannot be empty."
                sanitized[field] = text.upper() if field == "shelf_number" else text
            elif field == "price":
                try:
                    numeric = round(float(value), 2)
                except (TypeError, ValueError):
                    return False, "Error: Price must be a valid number."
                if numeric < 0:
                    return False, "Error: Price cannot be negative."
                sanitized[field] = numeric
            elif field == "available":
                if not isinstance(value, bool):
                    return False, "Error: Availability must be True or False."
                sanitized[field] = value

        ok, message = update_book_fields(self.catalogue, norm_id, sanitized)
        if ok:
            self._sync_availability_lists()
        return ok, message

    def remove_book(self, book_id: str) -> tuple[bool, str]:
        """Remove a book record from both catalogue dictionary and master list."""
        norm_id = clean_text_field(book_id).upper() if isinstance(book_id, str) else ""
        removed = withdraw_from_catalogue(self.catalogue, norm_id)
        if removed is None:
            return False, "Book Not Found"
        self.books = [book for book in self.books if book["book_id"] != norm_id]
        self._sync_availability_lists()
        return True, f"Book '{removed['title']}' ({norm_id}) removed successfully."

    def remove_duplicate_categories(self) -> set[str]:
        """Extract all book categories and convert to a set to remove duplicates."""
        return extract_unique_categories(self.books)

    def get_unique_authors(self) -> set[str]:
        """Return the set of unique authors in the library."""
        return extract_unique_authors(self.books)

    def get_unique_publishers(self) -> set[str]:
        """Return the set of unique publishers in the library."""
        return extract_unique_publishers(self.books)

    def count_available_books(self) -> int:
        """Count how many books currently have available == True."""
        count = 0
        for book in self.books:
            if book.get("available", False):
                count += 1
        return count

    def get_available_books(self) -> list[dict]:
        """Return a list of all currently available book dictionaries."""
        return [book for book in self.books if book.get("available", False)]

    def get_borrowed_books(self) -> list[dict]:
        """Return a list of all currently borrowed book dictionaries."""
        return [book for book in self.books if not book.get("available", True)]

    def find_books_by_author(self, author_name: str, partial: bool = True) -> list[dict]:
        """Return all books written by a matching author (case-insensitive)."""
        if not isinstance(author_name, str):
            return []
        cleaned = clean_text_field(author_name).lower()
        if not cleaned:
            return []
        if partial:
            return [book for book in self.books if cleaned in book["author"].lower()]
        return [book for book in self.books if book["author"].lower() == cleaned]

    def sort_books_alphabetically(self, reverse: bool = False) -> list[dict]:
        """Return a list of book dictionaries sorted alphabetically by title."""
        return sorted(self.books, key=lambda book: book["title"].lower(), reverse=reverse)

    def get_sorted_titles(self, reverse: bool = False) -> list[str]:
        """Extract all titles into a list and sort them alphabetically in place."""
        titles = [book["title"] for book in self.books]
        return sort_titles_in_place(titles, reverse=reverse)

    def organize_books_by_genre(self) -> dict[str, list[dict]]:
        """Group all book records into a dictionary mapped by category."""
        grouped: dict[str, list[dict]] = {}
        for book in self.books:
            category = book["category"]
            grouped.setdefault(category, []).append(book)
        return dict(sorted(grouped.items(), key=lambda pair: pair[0].lower()))

    def borrow_book(self, book_id: str, member_id: str | None = None) -> tuple[bool, str]:
        """Issue an available book and optionally register the borrower ID."""
        norm_id = clean_text_field(book_id).upper() if isinstance(book_id, str) else ""
        ok, msg = borrow_from_catalogue(self.catalogue, norm_id)
        if ok:
            if member_id:
                register_unique_member(self.member_ids, member_id)
            self._sync_availability_lists()
        return ok, msg

    def return_book(self, book_id: str) -> tuple[bool, str]:
        """Return a borrowed book and mark it available again."""
        norm_id = clean_text_field(book_id).upper() if isinstance(book_id, str) else ""
        ok, msg = return_to_catalogue(self.catalogue, norm_id)
        if ok:
            self._sync_availability_lists()
        return ok, msg

    def register_member(
        self,
        member_id: str,
        favorite_genres: list[str] | None = None,
    ) -> tuple[bool, str]:
        """Register a unique member ID into the member set and optional genre sets."""
        added = register_unique_member(self.member_ids, member_id)
        if not added:
            return False, f"Member ID '{member_id}' is invalid or already registered."
        cleaned_id = clean_text_field(member_id).upper()
        if favorite_genres:
            for genre in favorite_genres:
                norm_genre = normalize_title(genre)
                if norm_genre:
                    self.reader_groups.setdefault(norm_genre, set()).add(cleaned_id)
        return True, f"Member '{cleaned_id}' registered successfully."

    def analyze_genre_readers(self, genre_a: str, genre_b: str) -> dict:
        """Compare two reader sets using set union, intersection, and difference."""
        key_a = normalize_title(genre_a)
        key_b = normalize_title(genre_b)
        set_a = self.reader_groups.get(key_a, set())
        set_b = self.reader_groups.get(key_b, set())
        return analyze_reader_groups(set_a, set_b)

    def calculate_overdue_fine(self, days_overdue: int) -> float:
        """Compute overdue fine using the immutable configuration tuple."""
        return calculate_late_fine(days_overdue, self.config)

    def get_availability_summary(self) -> dict:
        """Summarize key inventory and set-based collection statistics."""
        total = len(self.books)
        available_count = self.count_available_books()
        return {
            "total_books": total,
            "available_count": available_count,
            "borrowed_count": total - available_count,
            "unique_categories_count": len(self.remove_duplicate_categories()),
            "unique_authors_count": len(self.get_unique_authors()),
            "unique_publishers_count": len(self.get_unique_publishers()),
            "registered_members_count": len(self.member_ids),
        }

    def display_books(self, books_subset: list[dict] | None = None) -> str:
        """Format either all books or a subset using string formatting helpers."""
        target = self.books if books_subset is None else books_subset
        if not target:
            return "No books found in the catalogue."
        lines = [
            f"{'ID':<8} {'Title':<28} {'Author':<22} {'Category':<16} {'Price':>7}  {'Status':<10}",
            "-" * 98,
        ]
        for book in target:
            status = "Available" if book["available"] else "Borrowed"
            title_col = book["title"][:26] + ".." if len(book["title"]) > 28 else book["title"]
            author_col = book["author"][:20] + ".." if len(book["author"]) > 22 else book["author"]
            lines.append(
                f"{book['book_id']:<8} {title_col:<28} {author_col:<22} "
                f"{book['category']:<16} {book['price']:>7.2f}  {status:<10}"
            )
        return "\n".join(lines)

    def generate_full_report(self) -> str:
        """Produce a comprehensive report showcasing all five integrated structures."""
        summary = self.get_availability_summary()
        categories = sorted(self.remove_duplicate_categories())
        authors = sorted(self.get_unique_authors())
        sorted_titles = self.get_sorted_titles()
        title_author_pairs = build_nested_book_pairs(self.books)
        fine_per_day, loan_days, max_books = self.config

        sections = [
            "=========================================================================",
            "           SMART LIBRARY MANAGEMENT SYSTEM - UNIT 2 FULL REPORT          ",
            "=========================================================================",
            f"Total Books: {summary['total_books']} | Available: {summary['available_count']} | "
            f"Borrowed: {summary['borrowed_count']}",
            f"Unique Categories ({summary['unique_categories_count']}): {', '.join(categories) or 'None'}",
            f"Unique Authors ({summary['unique_authors_count']}): {', '.join(authors) or 'None'}",
            f"Registered Members (Set): {summary['registered_members_count']}",
            f"Policy Config (Tuple): Fine/Day=${fine_per_day:.2f}, Loan={loan_days} days, Max Books={max_books}",
            "",
            "--- Catalogue Table (List of Book Dictionaries) ---",
            self.display_books(),
            "",
            "--- Alphabetically Sorted Titles (List.sort) ---",
            *(f"  {idx}. {title}" for idx, title in enumerate(sorted_titles, start=1)),
            "",
            "--- Nested [Title, Author] Summary Pairs (List of Lists) ---",
            *(f"  {pair}" for pair in title_author_pairs),
            "",
            "--- Tab-Separated String Report (join & f-strings) ---",
            format_library_report(self.books),
        ]
        return "\n".join(sections)

    def load_sample_data(
        self,
        books_path: str | Path,
        readers_path: str | Path | None = None,
    ) -> tuple[int, int]:
        """Load initial books and optional reader sets from JSON sample files."""
        books_loaded = 0
        readers_loaded = 0

        raw_books = json.loads(Path(books_path).read_text(encoding="utf-8"))
        for item in raw_books:
            ok, _ = self.add_book(
                book_id=item["book_id"],
                title=item["title"],
                author=item["author"],
                category=item["category"],
                isbn=item["isbn"],
                price=item["price"],
                publisher=item.get("publisher", "Independent Press"),
                shelf_number=item.get("shelf_number", "G-01"),
                publication=item.get("publication"),
                available=item.get("available", True),
            )
            if ok:
                books_loaded += 1

        if readers_path is not None and Path(readers_path).exists():
            raw_readers = json.loads(Path(readers_path).read_text(encoding="utf-8"))
            for member_id in raw_readers.get("member_ids", []):
                if register_unique_member(self.member_ids, member_id):
                    readers_loaded += 1
            for genre, readers in raw_readers.get("genre_readers", {}).items():
                self.reader_groups[normalize_title(genre)] = {
                    clean_text_field(r).upper() for r in readers if clean_text_field(r)
                }

        return books_loaded, readers_loaded

    def save_to_json(self, books_path: str | Path) -> None:
        """Save current book records to JSON (serializing tuples as JSON arrays)."""
        serializable = []
        for book in self.books:
            copy_rec = dict(book)
            if "isbn" in copy_rec and isinstance(copy_rec["isbn"], tuple):
                copy_rec["isbn"] = list(copy_rec["isbn"])
            if "publication" in copy_rec and isinstance(copy_rec["publication"], tuple):
                copy_rec["publication"] = list(copy_rec["publication"])
            serializable.append(copy_rec)
        Path(books_path).write_text(
            json.dumps(serializable, indent=2),
            encoding="utf-8",
        )
