"""Integration and edge-case tests for SmartLibrarySystem - Unit 2."""

import tempfile
import unittest
from pathlib import Path

from main import create_preloaded_system, run_non_interactive_demo
from src.library_system import SmartLibrarySystem


class TestSmartLibrarySystem(unittest.TestCase):
    def setUp(self) -> None:
        self.empty_lib = SmartLibrarySystem()
        self.preloaded = create_preloaded_system()

    def test_preloaded_dataset_counts_and_types(self):
        self.assertEqual(len(self.preloaded.books), 12)
        self.assertEqual(len(self.preloaded.catalogue), 12)
        self.assertEqual(self.preloaded.count_available_books(), 9)
        self.assertEqual(len(self.preloaded.get_borrowed_books()), 3)
        self.assertEqual(len(self.preloaded.member_ids), 5)  # 7 raw entries -> 5 unique
        # Confirm ISBN and publication remain immutable tuples after JSON load
        first = self.preloaded.books[0]
        self.assertIsInstance(first["isbn"], tuple)
        self.assertIsInstance(first["publication"], tuple)

    def test_add_book_normal_duplicate_and_invalid(self):
        ok, msg = self.empty_lib.add_book(
            book_id=" b1042 ",
            title="  1984  ",
            author="George Orwell",
            category="fiction",
            isbn="978-0-45-152493-5",
            price=9.99,
        )
        self.assertTrue(ok)
        self.assertIn("B1042", msg)
        self.assertEqual(self.empty_lib.books[0]["title"], "1984")
        self.assertEqual(self.empty_lib.books[0]["category"], "Fiction")
        self.assertEqual(self.empty_lib.books[0]["isbn"], ("978", "0451524935"))

        # Duplicate ID check (case-insensitive)
        ok_dup, msg_dup = self.empty_lib.add_book(
            book_id="B1042",
            title="Duplicate",
            author="Other",
            category="Fiction",
            isbn=("978", "0451524935"),
            price=5.0,
        )
        self.assertFalse(ok_dup)
        self.assertIn("already exists", msg_dup)

        # Invalid inputs
        self.assertFalse(self.empty_lib.add_book("", "Title", "Author", "Cat", "9780451524935", 10)[0])
        self.assertFalse(self.empty_lib.add_book("B2", "Title", "Author", "Cat", "123", 10)[0])
        self.assertFalse(self.empty_lib.add_book("B3", "Title", "Author", "Cat", "9780451524935", -5)[0])
        self.assertFalse(self.empty_lib.add_book("B4", "Title", "Author", "Cat", "9780451524935", "abc")[0])  # type: ignore[arg-type]

    def test_search_by_title_normal_boundary_case_sensitivity(self):
        # Empty library boundary
        self.assertEqual(self.empty_lib.search_by_title("Dune"), [])
        # Blank query boundary
        self.assertEqual(self.preloaded.search_by_title("   "), [])
        # Case sensitivity: DUNE vs dune
        upper_res = self.preloaded.search_by_title("DUNE")
        lower_res = self.preloaded.search_by_title("dune")
        self.assertEqual([b["book_id"] for b in upper_res], ["B1002", "B1011"])
        self.assertEqual(upper_res, lower_res)
        # Exact match
        exact_res = self.preloaded.search_by_title("dune", exact=True)
        self.assertEqual([b["book_id"] for b in exact_res], ["B1002"])
        # Non-existing title
        self.assertEqual(self.preloaded.search_by_title("Quantum Magic"), [])

    def test_update_book_details(self):
        ok, _ = self.preloaded.update_book_details("b1001", price=15.75, title="  the great gatsby  ")
        self.assertTrue(ok)
        rec = self.preloaded.search_by_id("B1001")
        self.assertIsNotNone(rec)
        assert rec is not None
        self.assertEqual(rec["price"], 15.75)
        self.assertEqual(rec["title"], "The Great Gatsby")

        # Missing ID & invalid fields/values
        self.assertFalse(self.preloaded.update_book_details("B9999", price=10)[0])
        self.assertFalse(self.preloaded.update_book_details("B1001", unknown_field="x")[0])
        self.assertFalse(self.preloaded.update_book_details("B1001", price=-1)[0])
        self.assertFalse(self.preloaded.update_book_details("B1001", title="   ")[0])
        self.assertFalse(self.preloaded.update_book_details("B1001", available="yes")[0])

    def test_remove_duplicate_categories_and_sets(self):
        self.assertEqual(self.empty_lib.remove_duplicate_categories(), set())
        cats = self.preloaded.remove_duplicate_categories()
        self.assertEqual(cats, {"Fiction", "Sci-Fi", "Programming", "History", "Self-Help"})
        self.assertEqual(len(self.preloaded.get_unique_authors()), 10)  # Orwell & Herbert each have 2 books
        self.assertIn("Scribner", self.preloaded.get_unique_publishers())

    def test_count_available_find_author_sort_and_genre_grouping(self):
        self.assertEqual(self.empty_lib.count_available_books(), 0)
        self.assertEqual(self.empty_lib.get_sorted_titles(), [])

        orwell = self.preloaded.find_books_by_author("george orwell")
        self.assertEqual([b["title"] for b in orwell], ["1984", "Animal Farm"])
        self.assertEqual(self.preloaded.find_books_by_author("Unknown Author"), [])

        sorted_titles = self.preloaded.get_sorted_titles()
        self.assertEqual(sorted_titles[0], "1984")
        self.assertEqual(sorted_titles[-1], "The Great Gatsby")
        sorted_dicts = self.preloaded.sort_books_alphabetically()
        self.assertEqual([b["title"] for b in sorted_dicts], sorted_titles)

        grouped = self.preloaded.organize_books_by_genre()
        self.assertEqual(len(grouped["Fiction"]), 3)
        self.assertEqual(len(grouped["Programming"]), 3)
        self.assertEqual(len(grouped["Sci-Fi"]), 3)

    def test_borrow_return_remove_members_and_save(self):
        # Borrow available book & register member
        self.assertTrue(self.preloaded.borrow_book("B1001", member_id="M200")[0])
        self.assertIn("M200", self.preloaded.member_ids)
        self.assertEqual(self.preloaded.count_available_books(), 8)
        self.assertIn("The Great Gatsby", self.preloaded.borrowed_titles)

        # Borrow already borrowed book
        self.assertFalse(self.preloaded.borrow_book("B1001")[0])

        # Return book
        self.assertTrue(self.preloaded.return_book("B1001")[0])
        self.assertEqual(self.preloaded.count_available_books(), 9)
        self.assertFalse(self.preloaded.return_book("B1001")[0])

        # Remove book
        self.assertTrue(self.preloaded.remove_book("B1012")[0])
        self.assertIsNone(self.preloaded.search_by_id("B1012"))
        self.assertFalse(self.preloaded.remove_book("B1012")[0])

        # Member registration & genre set analytics & fine
        self.assertTrue(self.preloaded.register_member("M300", ["Fiction", "History"])[0])
        self.assertFalse(self.preloaded.register_member("M300")[0])
        cmp_res = self.preloaded.analyze_genre_readers("Fiction", "Sci-Fi")
        self.assertEqual(cmp_res["intersection_operator"], {"M102"})
        self.assertEqual(self.preloaded.calculate_overdue_fine(3), 15.0)

        # Save and reload round-trip
        with tempfile.TemporaryDirectory() as tmpdir:
            out_json = Path(tmpdir) / "books_out.json"
            self.preloaded.save_to_json(out_json)
            reloaded = SmartLibrarySystem()
            loaded_count, _ = reloaded.load_sample_data(out_json)
            self.assertEqual(loaded_count, 11)
            self.assertIsInstance(reloaded.books[0]["isbn"], tuple)

    def test_non_interactive_demo_and_report_output(self):
        report = run_non_interactive_demo(save_report=False)
        self.assertIn("SMART LIBRARY MANAGEMENT SYSTEM - UNIT 2 FULL REPORT", report)
        self.assertIn("Fluent Python", report)
        self.assertIn("B1099", report)


if __name__ == "__main__":
    unittest.main()
