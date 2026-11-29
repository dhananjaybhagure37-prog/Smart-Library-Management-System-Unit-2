# Smart Library Management System – Unit 2

**Unit:** Python Programming – Unit 2 (Data Structures and Collection Management)  
**Author:** Bhagure Dhananjay Dnyandeo (`AIML FY-B`, PRN: `2126UMLM1080`)  
**Repository Name:** `Smart-Library-Management-System-Unit-2`  

A complete, standalone Python application demonstrating how Python's five built-in data structures—**Strings**, **Lists**, **Tuples**, **Sets**, and **Dictionaries**—work together to build a structured **Smart Library Management System**.

> **Note:** This is an independent Unit 2 project built from the Unit 2 specification without merging Unit 1 source files.

---

## Key Features

- **Store Multiple Book Records:** Validates unique Book IDs, normalizes text fields, packs immutable ISBN & publication tuples, and stores complete dictionary records in both an ordered list and an ID-indexed nested catalogue.
- **Search Books by Title:** Case-insensitive exact and partial keyword matching using normalized strings.
- **Update Book Details:** Safe field validation and updates using `dict.update()` with automatic synchronization of available/borrowed lists.
- **Remove Duplicate Categories:** Extracts category fields into a list and converts them into a `set` to discard repeats automatically.
- **Count Available Books:** Tracks and summarizes available vs. borrowed books.
- **Find Books by Author:** Case-insensitive author search plus unique author roster via sets.
- **Sort Books Alphabetically:** Non-destructive alphabetical sorting of records and in-place sorting of title lists.
- **Borrow / Return / Withdraw & Genre Grouping:** Full availability workflow, member ID deduplication (`set`), genre-to-books grouping (`dict[str, list[dict]]`), reader overlap analytics (`|`, `&`, `-`), and overdue fine calculation using immutable tuple constants.

---

## Five Python Data Structures Implemented

| Data Structure | Module | Key Capabilities & Methods Covered |
|---|---|---|
| **Strings (`str`)** | [src/string_operations.py](src/string_operations.py) | Single/double/triple quotes, indexing, slicing, `+`, f-strings, `\n`/`\t`, immutability check, `upper()`, `lower()`, `title()`, `capitalize()`, `strip()`, `split()`, `join()`, `replace()`, `find()`, `count()`, `startswith()`, `endswith()`, ISBN-13 validation |
| **Lists (`list`)** | [src/list_operations.py](src/list_operations.py) | Indexing (positive/negative), traversal, nested `[title, author]` pairs, in-place mutation, list comprehensions, `append()`, `insert()`, `extend()`, `remove()`, `pop()`, `clear()`, `index()`, `count()`, `sort()`, `reverse()` |
| **Tuples (`tuple`)** | [src/tuple_operations.py](src/tuple_operations.py) | Creation, packing, unpacking, nested `(isbn, publication)` tuples, `count()`, `index()`, immutability proof (`TypeError`), fixed library fine/loan configuration |
| **Sets (`set`)** | [src/set_operations.py](src/set_operations.py) | `set()` & `{}` creation, `add()`, `remove()`, `discard()`, `union()` / `\|`, `intersection()` / `&`, `difference()` / `-`, `in` membership, deduplication of categories, authors, publishers, and member IDs |
| **Dictionaries (`dict`)** | [src/dictionary_library.py](src/dictionary_library.py) | Complete 10-field book records, nested `catalogue` keyed by `book_id`, `keys()`, `values()`, `items()`, `get()`, `update()`, `pop()`, `popitem()`, `clear()` |

---

## Project Structure

```text
Smart-Library-Management-System-Unit-2/
├── main.py                                    # Interactive CLI, --demo, and --demos runner
├── requirements.txt                           # Standard library runtime + optional chart deps
├── .gitignore
├── README.md
├── data/
│   ├── books_sample.json                      # Preloaded 12-book sample catalogue
│   ├── books_sample.csv                       # Tabular CSV version of sample catalogue
│   └── readers_sample.json                    # Sample member IDs (with duplicates) & genre reader sets
├── src/
│   ├── __init__.py
│   ├── string_operations.py                   # String processing programs & demos
│   ├── list_operations.py                     # List management programs & demos
│   ├── tuple_operations.py                    # Tuple demonstrations & fine config
│   ├── set_operations.py                      # Set operations & deduplication
│   ├── dictionary_library.py                  # Dictionary-based book & catalogue programs
│   └── library_system.py                      # Integrated SmartLibrarySystem class
├── docs/
│   ├── 01_Data_Structure_Selection_Report.md
│   ├── 02_Problem_Analysis_Report.md          # 8 core problems analyzed
│   ├── 03_Algorithms.md                       # Numbered plain-language algorithms
│   ├── 04_Flowcharts.md                       # Flowchart index + Mermaid + PNG links
│   ├── 05_Pseudocode.md                       # Structured pseudocode
│   ├── 06_Collection_Integration_Report.md
│   ├── 07_Testing_Report_and_Trace_Tables.md  # Trace tables, test matrix & test results
│   └── images/                                # 9 high-resolution flowchart PNGs
├── scripts/
│   └── generate_flowcharts.py                 # Reproducible matplotlib flowchart generator
├── reports/
│   └── library_unit2_report.txt               # Generated full report from --demo
└── tests/
    ├── __init__.py
    ├── test_data_structures.py                # Unit tests for all 5 data structures
    └── test_library_system.py                 # Integration & edge-case tests
```

---

## Quick Start & Usage

Requires **Python 3.10+** (runs using the **Python Standard Library** only; `matplotlib` and `Pillow` are only needed if regenerating PNG flowcharts).

### 1. Run Interactive Library Menu
```bash
python main.py
```

### 2. Run Non-Interactive Full Feature Demo (Exports Report)
```bash
python main.py --demo
```

### 3. Run All Five Data Structure Demonstration Programs
```bash
python main.py --demos
```
Or run any individual data structure module directly:
```bash
python -m src.string_operations
python -m src.list_operations
python -m src.tuple_operations
python -m src.set_operations
python -m src.dictionary_library
```

### 4. Run Automated Unit & Integration Tests
```bash
python -m unittest discover -s tests -v
```

### 5. Regenerate Flowchart PNG Images (Optional)
```bash
python scripts/generate_flowcharts.py
```

---

## Documentation Deliverables

1. [Data Structure Selection Report](docs/01_Data_Structure_Selection_Report.md)
2. [Problem Analysis Report (Eight Core Problems)](docs/02_Problem_Analysis_Report.md)
3. [Algorithm Design Document](docs/03_Algorithms.md)
4. [Flowchart Collection & PNG Diagrams](docs/04_Flowcharts.md)
5. [Pseudocode Document](docs/05_Pseudocode.md)
6. [Collection Integration Report](docs/06_Collection_Integration_Report.md)
7. [Testing Report & Trace Tables](docs/07_Testing_Report_and_Trace_Tables.md)
