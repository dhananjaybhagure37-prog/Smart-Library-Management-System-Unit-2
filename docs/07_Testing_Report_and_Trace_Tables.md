# Deliverable 7: Testing Report and Trace Tables

**Project:** Smart Library Management System – Unit 2  
**Test Suites:** [tests/test_data_structures.py](../tests/test_data_structures.py), [tests/test_library_system.py](../tests/test_library_system.py)

---

## 1. Trace Tables (Dry-Run Verification Across All 5 Data Structures)

### Trace Table 1 — Dictionary & List Integration: `add_book()` (Empty Library)
Call: `system.add_book("B1042", "  1984 ", "George Orwell", "fiction", "978-0-45-152493-5", 9.99)`

| Step | Variable / Action | Value / Result |
|---|---|---|
| 1 | `self.books` (before), `self.catalogue` (before) | `[]`, `{}` |
| 2 | `norm_id = clean_text_field("B1042").upper()` | `"B1042"` |
| 3 | Check `norm_id in self.catalogue` | `False` (ID is unique) |
| 4 | `norm_title = normalize_title("  1984 ")` | `"1984"` |
| 5 | `norm_category = normalize_title("fiction")` | `"Fiction"` |
| 6 | `_coerce_isbn_tuple("978-0-45-152493-5")` | `("978", "0451524935")` |
| 7 | `create_book_record(...)` | `{'book_id': 'B1042', 'title': '1984', 'available': True, ...}` |
| 8 | `add_book_to_catalogue` + `self.books.append` | Stored in both `catalogue["B1042"]` and `books[0]` |
| 9 | `_sync_availability_lists()` | `available_titles = ["1984"]`, `borrowed_titles = []` |
| 10 | Return value | `(True, "Book '1984' (B1042) added successfully.")` |

---

### Trace Table 2 — String Processing: `validate_isbn()` & `demonstrate_string_immutability()`
Call: `validate_isbn("978-0-13-468599-1")` and `demonstrate_string_immutability("Dune")`

| Step | Expression / Action | Value / State |
|---|---|---|
| 1 | `isbn` input | `"978-0-13-468599-1"` |
| 2 | `digits_only = isbn.strip().replace("-", "").replace(" ", "")` | `"9780134685991"` |
| 3 | `digits_only.isdigit()` | `True` |
| 4 | `len(digits_only) == 13` | `True` (returns `True`) |
| 5 | `sample = "Dune"`, `upper_copy = sample.upper()` | `"DUNE"`, `id(sample) != id(upper_copy)` |
| 6 | Attempt `sample[0] = "J"` | Raises `TypeError: 'str' object does not support item assignment` |
| 7 | `sample` after error | Still `"Dune"` (immutability verified) |

---

### Trace Table 3 — List Operations: `sort_titles_in_place()` & `filter_long_titles()`
Call: `titles = ["1984", "Dune", "Emma"]`, `titles.append("Atomic Habits")`, `sort_titles_in_place(titles)`

| Step | Action | `titles` State |
|---|---|---|
| 1 | Initial list | `['1984', 'Dune', 'Emma']` |
| 2 | `titles.append("Atomic Habits")` | `['1984', 'Dune', 'Emma', 'Atomic Habits']` |
| 3 | `titles.sort(key=str.lower)` | `['1984', 'Atomic Habits', 'Dune', 'Emma']` |
| 4 | Comprehension `[t for t in titles if len(t) > 4]` | `['Atomic Habits']` |

---

### Trace Table 4 — Tuple Operations: `unpack_nested_book_metadata()` & `calculate_late_fine()`
Call: `nested = (("978", "0134685991"), (2020, "3rd Edition", "Pearson"))`, `calculate_late_fine(4, (5.0, 14, 3))`

| Step | Expression | Result |
|---|---|---|
| 1 | Unpack `(prefix, code), (year, edition, publisher) = nested` | `prefix='978'`, `code='0134685991'`, `year=2020`, `edition='3rd Edition'`, `publisher='Pearson'` |
| 2 | Attempt `isbn_tuple[0] = "979"` | Raises `TypeError: 'tuple' object does not support item assignment` |
| 3 | Check `days_overdue <= 0` (`4 <= 0`) | `False` |
| 4 | Unpack `fine_per_day, _loan_days, _max_books = (5.0, 14, 3)` | `fine_per_day = 5.0` |
| 5 | `round(4 * 5.0, 2)` | `20.0` |

---

### Trace Table 5 — Set Operations: `extract_unique_categories()` & `analyze_reader_groups()`
Inputs: `books` categories `["Fiction", "Sci-Fi", "Fiction", "History", "Sci-Fi"]`; `fiction = {"Aisha", "Ben", "Chen"}`, `scifi = {"Ben", "Divya"}`

| Step | Operation | Result |
|---|---|---|
| 1 | Collect list `all_categories` | `['Fiction', 'Sci-Fi', 'Fiction', 'History', 'Sci-Fi']` |
| 2 | `set(all_categories)` | `{'Fiction', 'History', 'Sci-Fi'}` (duplicates removed) |
| 3 | Union `fiction \| scifi` | `{'Aisha', 'Ben', 'Chen', 'Divya'}` |
| 4 | Intersection `fiction & scifi` | `{'Ben'}` |
| 5 | Difference `fiction - scifi` | `{'Aisha', 'Chen'}` |

---

### Trace Table 6 — Integrated Title Search: `search_by_title("DUNE")` vs Empty Library
Dataset: `books_sample.json` (12 books) vs empty `SmartLibrarySystem()`

| Step | Target Library | `query` | Loop / Result |
|---|---|---|---|
| 1 | `empty_lib` (`[]`) | `"Dune"` | Loop executes 0 times -> returns `[]` (no crash) |
| 2 | `preloaded` (12 books) | `"DUNE"` | `cleaned = "dune"` |
| 3 | Book `B1001` (`"The Great Gatsby"`) | `"dune"` | `"dune" in "the great gatsby"` -> `False` |
| 4 | Book `B1002` (`"Dune"`) | `"dune"` | `"dune" in "dune"` -> `True` (appended) |
| 5 | Book `B1011` (`"Dune Messiah"`) | `"dune"` | `"dune" in "dune messiah"` -> `True` (appended) |
| 6 | Final output | `"DUNE"` | `[B1002, B1011]` (matches `search_by_title("dune")` identically) |

---

## 2. Systematic Test Case Matrix

| ID | Test Category | Feature / Operation | Input | Expected Outcome | Observed Result |
|---|---|---|---|---|---|
| TC-01 | Normal Input | Load sample dataset | `books_sample.json`, `readers_sample.json` | 12 books, 9 available, 5 unique members, tuples preserved | **Pass** |
| TC-02 | Normal Input | Add valid book | `B1042`, `"  1984 "`, valid ISBN-13, `9.99` | Book normalized and added to `books` & `catalogue` | **Pass** |
| TC-03 | Duplicate Record | Add duplicate Book ID | `B1042` added a second time | Rejected with `"Book already exists"` message | **Pass** |
| TC-04 | Invalid Input | Invalid ISBN / negative price / empty ID | `"123"`, `-5`, `"abc"`, `""` | Rejected cleanly with validation message, no crash | **Pass** |
| TC-05 | Case Sensitivity | Search book by title | `"DUNE"` vs `"dune"` | Both return `[B1002, B1011]` | **Pass** |
| TC-06 | Boundary Case | Search empty catalogue or blank query | `empty_lib.search_by_title("Dune")` / `"   "` | Returns `[]` cleanly, no exception | **Pass** |
| TC-07 | Invalid Input | Search non-existent title | `"Quantum Magic"` | Returns `[]` (CLI prints `"Book Not Found"`) | **Pass** |
| TC-08 | Normal Input | Update book details | `update_book_details("b1001", price=15.75)` | Price updated to `15.75` | **Pass** |
| TC-09 | Invalid Input | Update missing ID or unknown field | `"B9999"` or `unknown_field="x"` | Returns `(False, ...)` error message | **Pass** |
| TC-10 | Set Deduplication | Remove duplicate categories | 12 books across 5 categories | Returns 5 unique categories `{Fiction, Sci-Fi, Programming, History, Self-Help}` | **Pass** |
| TC-11 | Author Lookup | Find books by author | `"george orwell"` | Returns `["1984", "Animal Farm"]` | **Pass** |
| TC-12 | Sorting | Sort books alphabetically | 12 sample books & empty library | Sorted `1984` .. `The Great Gatsby`; empty returns `[]` | **Pass** |
| TC-13 | Borrow / Return | Borrow available, borrow again, return | `B1001` borrow -> borrow -> return -> return | 1st borrow succeeds; 2nd blocked; 1st return succeeds; 2nd blocked | **Pass** |
| TC-14 | Immutability | String & Tuple item reassignment | `sample[0] = "J"`, `isbn[0] = "979"` | `TypeError` caught; values unchanged | **Pass** |
| TC-15 | CLI Interaction | Menu options `0..13` + invalid choice `99` | Piped stdin smoke test | All options succeed cleanly; exits with code 0 | **Pass** |

---

## 3. Automated Test Execution Summary

Command run from repository root:
```bash
python -m unittest discover -s tests -v
```

**Observed Output Summary:**
- **Tests run:** `18` (`test_data_structures.py`: 10 test methods; `test_library_system.py`: 8 test methods)
- **Result:** `OK` (`18 passed, 0 failed, 0 skipped` in `0.006s`)
- **Additional verification:**
  - `python main.py --demos`: All 5 data structure standalone demos executed with exit code `0`.
  - `python main.py --demo`: Preloaded 12 books and 5 members, ran all Unit 2 operations, and exported [reports/library_unit2_report.txt](../reports/library_unit2_report.txt).
  - Interactive CLI smoke test across menu choices `1` through `13`, invalid choice `99`, and exit `0`: passed cleanly (485 output lines, exit code `0`).
