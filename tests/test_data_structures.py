"""Unit tests covering all five Python data structures for Unit 2."""

import unittest

from src.dictionary_library import (
    add_book_to_catalogue,
    borrow_from_catalogue,
    build_catalogue_summary_lines,
    clear_book_record,
    create_book_record,
    demonstrate_all_dictionary_methods,
    get_book_field,
    inspect_book_record,
    pop_last_field,
    remove_field_from_record,
    return_to_catalogue,
    update_book_fields,
    withdraw_from_catalogue,
)
from src.list_operations import (
    add_title_to_inventory,
    build_nested_book_pairs,
    clear_inventory,
    count_title_occurrences,
    create_inventory_list,
    demonstrate_all_list_methods,
    extract_authors_list,
    filter_long_titles,
    find_title_position,
    merge_title_batches,
    pop_title_at,
    remove_title_from_inventory,
    reverse_titles_in_place,
    sort_titles_in_place,
    split_available_and_borrowed_titles,
    traverse_inventory,
)
from src.set_operations import (
    analyze_reader_groups,
    check_category_membership,
    demonstrate_all_set_operations,
    discard_category_safe,
    extract_unique_authors,
    extract_unique_categories,
    extract_unique_publishers,
    register_unique_member,
    remove_category_strict,
)
from src.string_operations import (
    clean_text_field,
    count_substring_occurrences,
    count_word_in_report,
    demonstrate_all_string_methods,
    demonstrate_string_immutability,
    format_library_report,
    normalize_title,
    search_keyword_in_titles,
    split_isbn_parts,
    validate_isbn,
)
from src.tuple_operations import (
    LIBRARY_CONFIG,
    calculate_late_fine,
    create_isbn_tuple,
    create_nested_book_metadata,
    create_publication_tuple,
    demonstrate_all_tuple_features,
    demonstrate_tuple_immutability,
    inspect_tuple_methods,
    unpack_isbn_tuple,
    unpack_nested_book_metadata,
)


class TestStringOperations(unittest.TestCase):
    def test_all_twelve_methods_and_immutability(self):
        res = demonstrate_all_string_methods()
        methods = res["methods"]
        self.assertEqual(methods["upper"], "DUNE")
        self.assertEqual(methods["lower"], "dune")
        self.assertEqual(methods["title"], "The Great Gatsby")
        self.assertEqual(methods["capitalize"], "Dune")
        self.assertEqual(methods["strip"], "the great gatsby")
        self.assertEqual(methods["split"], ["Fiction", "Sci-Fi", "Programming"])
        self.assertEqual(methods["join"], "Fiction | Sci-Fi | Programming")
        self.assertEqual(methods["replace"], "Done")
        self.assertEqual(methods["find"], 2)
        self.assertEqual(methods["count"], 3)
        self.assertTrue(methods["startswith"])
        self.assertTrue(methods["endswith"])

        immut = demonstrate_string_immutability("Dune")
        self.assertTrue(immut["distinct_objects"])
        self.assertIn("does not support item assignment", immut["mutation_error"])
        self.assertEqual(immut["original"], "Dune")

    def test_practical_string_tasks(self):
        self.assertEqual(clean_text_field("  hello   world "), "hello world")
        self.assertEqual(normalize_title("  the   great gatsby "), "The Great Gatsby")
        self.assertTrue(validate_isbn("978-0-13-468599-1"))
        self.assertFalse(validate_isbn("978-abc-123"))
        self.assertFalse(validate_isbn("12345"))
        self.assertEqual(split_isbn_parts("978-0-13-468599-1"), ("978", "0134685991"))
        with self.assertRaises(ValueError):
            split_isbn_parts("invalid-isbn")

        matches = search_keyword_in_titles(["Dune", "Python Crash Course", "Fluent Python"], "PYTHON")
        self.assertEqual(matches, ["Python Crash Course", "Fluent Python"])
        self.assertEqual(search_keyword_in_titles(["Dune"], "   "), [])

        self.assertEqual(count_word_in_report("Python is great. Python!", "python"), 2)
        self.assertEqual(count_substring_occurrences("banana", "a"), 3)

        report_empty = format_library_report([])
        self.assertIn("No book records available.", report_empty)
        report_filled = format_library_report(
            [{"book_id": "B1", "title": "Dune", "author": "Frank Herbert", "available": True}]
        )
        self.assertIn("B1", report_filled)
        self.assertIn("Available", report_filled)


class TestListOperations(unittest.TestCase):
    def test_all_ten_list_methods_and_comprehensions(self):
        res = demonstrate_all_list_methods()
        self.assertEqual(res["indexing"]["first"], "1984")
        self.assertEqual(res["indexing"]["last"], "Emma")
        self.assertEqual(res["indexing"]["updated_in_place"][1], "Dune Messiah")
        self.assertEqual(res["methods"]["sorted"], ["1984", "Atomic Habits", "Clean Code", "Dune", "Emma"])
        self.assertEqual(res["methods"]["reversed"], ["Emma", "Dune", "Clean Code", "Atomic Habits", "1984"])
        self.assertEqual(res["methods"]["cleared"], [])
        self.assertEqual(res["list_comprehension_long_titles"], ["Atomic Habits"])

    def test_list_helper_functions(self):
        inv = create_inventory_list(["Dune"])
        add_title_to_inventory(inv, "1984", position=0)
        add_title_to_inventory(inv, "Emma")
        merge_title_batches(inv, ["Clean Code", "Dune"])
        self.assertEqual(count_title_occurrences(inv, "Dune"), 2)
        self.assertEqual(find_title_position(inv, "Emma"), 2)
        self.assertEqual(find_title_position(inv, "Missing"), -1)

        self.assertTrue(remove_title_from_inventory(inv, "Dune"))
        self.assertFalse(remove_title_from_inventory(inv, "Missing"))
        self.assertEqual(pop_title_at(inv, 0), "1984")
        self.assertIsNone(pop_title_at(inv, 99))

        sort_titles_in_place(inv)
        self.assertEqual(inv, ["Clean Code", "Dune", "Emma"])
        reverse_titles_in_place(inv)
        self.assertEqual(inv, ["Emma", "Dune", "Clean Code"])

        lines = traverse_inventory(inv)
        self.assertEqual(lines[0], "1. Emma")
        clear_inventory(inv)
        self.assertEqual(inv, [])
        self.assertIsNone(pop_title_at(inv))

        sample_books = [
            {"title": "Dune", "author": "Frank Herbert", "available": True},
            {"title": "1984", "author": "George Orwell", "available": False},
        ]
        self.assertEqual(build_nested_book_pairs(sample_books), [["Dune", "Frank Herbert"], ["1984", "George Orwell"]])
        self.assertEqual(extract_authors_list(sample_books), ["Frank Herbert", "George Orwell"])
        avail, borrowed = split_available_and_borrowed_titles(sample_books)
        self.assertEqual(avail, ["Dune"])
        self.assertEqual(borrowed, ["1984"])
        self.assertEqual(filter_long_titles(["1984", "Atomic Habits"], 4), ["Atomic Habits"])


class TestTupleOperations(unittest.TestCase):
    def test_tuple_packing_unpacking_nested_and_immutability(self):
        res = demonstrate_all_tuple_features()
        self.assertEqual(res["creation_and_packing"]["single_element_tuple"], ("Fiction",))
        self.assertEqual(res["unpacking"]["prefix"], "978")
        self.assertEqual(res["unpacking"]["year"], 2020)
        self.assertEqual(res["unpacked_nested"]["publisher"], "Pearson")
        self.assertEqual(res["methods"]["count"], 2)
        self.assertEqual(res["methods"]["index"], 0)
        self.assertTrue(res["immutability"]["unchanged"])
        self.assertIn("does not support item assignment", res["immutability"]["mutation_error"])

    def test_tuple_helpers_and_fines(self):
        isbn = create_isbn_tuple("978", "0441172719")
        self.assertEqual(unpack_isbn_tuple(isbn), ("978", "0441172719"))
        pub = create_publication_tuple(1965, "1st Edition", "Chilton")
        nested = create_nested_book_metadata(isbn, pub)
        unpacked = unpack_nested_book_metadata(nested)
        self.assertEqual(unpacked["year"], 1965)
        self.assertEqual(inspect_tuple_methods((1, 2, 1), 3)["index"], -1)
        self.assertEqual(calculate_late_fine(0, LIBRARY_CONFIG), 0.0)
        self.assertEqual(calculate_late_fine(-2, LIBRARY_CONFIG), 0.0)
        self.assertEqual(calculate_late_fine(4, LIBRARY_CONFIG), 20.0)
        self.assertTrue(demonstrate_tuple_immutability(isbn)["unchanged"])


class TestSetOperations(unittest.TestCase):
    def test_set_deduplication_and_algebra(self):
        res = demonstrate_all_set_operations()
        self.assertEqual(res["empty_set_type"], "set")
        self.assertEqual(res["deduplicated_categories"], ["Fiction", "History", "Sci-Fi"])
        self.assertEqual(res["after_add_discard_remove"], ["Fiction", "Programming", "Sci-Fi"])
        self.assertTrue(res["membership_fiction"])
        self.assertTrue(res["remove_missing_error"].startswith("KeyError"))
        self.assertEqual(res["reader_groups"]["intersection"], ["Ben"])
        self.assertEqual(res["reader_groups"]["union"], ["Aisha", "Ben", "Chen", "Divya"])
        self.assertTrue(res["member_registration"]["added_M103"])
        self.assertTrue(res["member_registration"]["duplicate_M101_blocked"])

    def test_set_helpers(self):
        books = [
            {"category": "Fiction", "author": "Orwell", "publisher": "Secker"},
            {"category": "Fiction", "author": "Orwell", "publisher": "Secker"},
            {"category": "Sci-Fi", "author": "Herbert", "publisher": "Chilton"},
        ]
        self.assertEqual(extract_unique_categories(books), {"Fiction", "Sci-Fi"})
        self.assertEqual(extract_unique_authors(books), {"Orwell", "Herbert"})
        self.assertEqual(extract_unique_publishers(books), {"Secker", "Chilton"})

        cats = {"Fiction", "Sci-Fi"}
        discard_category_safe(cats, "NonExistent")
        self.assertEqual(cats, {"Fiction", "Sci-Fi"})
        remove_category_strict(cats, "Sci-Fi")
        self.assertEqual(cats, {"Fiction"})
        with self.assertRaises(KeyError):
            remove_category_strict(cats, "Sci-Fi")

        self.assertTrue(check_category_membership({"Fiction"}, "Fiction"))
        members: set[str] = set()
        self.assertTrue(register_unique_member(members, " m101 "))
        self.assertFalse(register_unique_member(members, "M101"))
        self.assertFalse(register_unique_member(members, "   "))

        cmp_res = analyze_reader_groups({"A", "B"}, {"B", "C"})
        self.assertEqual(cmp_res["union_operator"], cmp_res["union_method"])
        self.assertEqual(cmp_res["intersection_operator"], {"B"})
        self.assertEqual(cmp_res["difference_a_only_method"], {"A"})


class TestDictionaryLibrary(unittest.TestCase):
    def test_all_eight_dictionary_methods(self):
        res = demonstrate_all_dictionary_methods()
        self.assertIn("book_id", res["views"]["keys"])
        self.assertIn("The Great Gatsby", res["views"]["values"])
        self.assertIn(("category", "Fiction"), res["views"]["items"])
        self.assertEqual(res["get_existing_price"], 12.99)
        self.assertEqual(res["get_missing_default"], 0)
        self.assertFalse(res["after_update_B1042"]["available"])
        self.assertEqual(res["after_update_B1042"]["price"], 11.99)
        self.assertEqual(res["popped_shelf"], "A-14")
        self.assertEqual(res["popitem_pair"], ("price", 11.99))
        self.assertEqual(res["cleared_temp"], {})

    def test_catalogue_crud_and_borrow_return(self):
        cat: dict[str, dict] = {}
        rec = create_book_record("B1", "Dune", "Frank Herbert", "Chilton", "Sci-Fi", True, 14.5, "S-1")
        ok, _ = add_book_to_catalogue(cat, rec)
        self.assertTrue(ok)
        ok_dup, _ = add_book_to_catalogue(cat, rec)
        self.assertFalse(ok_dup)

        self.assertEqual(get_book_field(rec, "missing", "N/A"), "N/A")
        self.assertTrue(update_book_fields(cat, "B1", {"price": 15.0})[0])
        self.assertFalse(update_book_fields(cat, "B999", {"price": 10.0})[0])

        self.assertTrue(borrow_from_catalogue(cat, "B1")[0])
        self.assertFalse(borrow_from_catalogue(cat, "B1")[0])
        self.assertTrue(return_to_catalogue(cat, "B1")[0])
        self.assertFalse(return_to_catalogue(cat, "B1")[0])
        self.assertFalse(borrow_from_catalogue(cat, "MISSING")[0])
        self.assertFalse(return_to_catalogue(cat, "MISSING")[0])

        lines = build_catalogue_summary_lines(cat)
        self.assertEqual(len(lines), 1)
        self.assertIn("B1 -> Dune", lines[0])

        popped_val = remove_field_from_record(rec, "publisher")
        self.assertEqual(popped_val, "Chilton")
        self.assertIsNotNone(pop_last_field(rec))
        clear_book_record(rec)
        self.assertIsNone(pop_last_field(rec))
        self.assertIsNotNone(withdraw_from_catalogue(cat, "B1"))
        self.assertIsNone(withdraw_from_catalogue(cat, "B1"))
        self.assertEqual(inspect_book_record({"a": 1})["keys"], ["a"])


if __name__ == "__main__":
    unittest.main()
