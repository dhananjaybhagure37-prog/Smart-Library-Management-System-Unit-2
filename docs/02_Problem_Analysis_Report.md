# Deliverable 2: Problem Analysis Report (Eight Core Problems)

**Project:** Smart Library Management System – Unit 2  

Every core library problem is analyzed below using the structured five-part Unit 2 template: **Inputs**, **Expected Output**, **Required Data**, **Appropriate Data Structure**, and **Processing Steps**.

---

## Problem 1: Store Details of Multiple Books

| Analysis Dimension | Details |
|---|---|
| **Inputs** | Multiple book entries, each supplying `book_id`, `title`, `author`, `publisher`, `category`, `isbn`, `price`, `shelf_number`, `publication`, and `available` status. |
| **Expected Output** | All book records stored cleanly in memory with duplicate Book IDs rejected and confirmation messages returned. |
| **Required Data** | Individual labeled book fields, fixed metadata (`isbn`, `publication`), and an ordered master container capable of growing as books arrive. |
| **Appropriate Data Structure** | **List of Dictionaries** (`list[dict]`) combined with a **Nested Dictionary** (`dict[str, dict]`) keyed by `book_id`, with **Tuples** for `isbn` and `publication`. |
| **Processing Steps** | 1. Clean and normalize input strings.<br>2. Check whether `book_id` already exists in `catalogue`.<br>3. Validate numeric price and 13-digit ISBN.<br>4. Pack fixed values into tuples and create a book dictionary.<br>5. Append the dictionary to `books` and insert it into `catalogue[book_id]`. |

---

## Problem 2: Search Books by Title

| Analysis Dimension | Details |
|---|---|
| **Inputs** | A title or title keyword string entered by the user (`query`), plus the master collection of books. |
| **Expected Output** | All matching book records displayed in a formatted table, or `"Book Not Found"` if no record matches (or if the library is empty). |
| **Required Data** | The `title` string field from every stored book record. |
| **Appropriate Data Structure** | **List** (to traverse records and collect matches) + **String** (`.strip()`, `.lower()`, substring check `in` / `find()` for case-insensitive matching). |
| **Processing Steps** | 1. Clean and lowercase `query`; return empty list immediately if blank.<br>2. Traverse every book dictionary in `books`.<br>3. Compare `query` against `book["title"].lower()`.<br>4. Append matching dictionaries to `matches`.<br>5. Display `matches` if non-empty, else display `"Book Not Found"`. |

---

## Problem 3: Display All Available Books

| Analysis Dimension | Details |
|---|---|
| **Inputs** | Current master inventory (`books`) containing both available (`True`) and borrowed (`False`) records. |
| **Expected Output** | A formatted list/table containing only books where `available == True`, or a clear message when none are available. |
| **Required Data** | Each book's `book_id`, `title`, `author`, `category`, `price`, and `available` boolean flag. |
| **Appropriate Data Structure** | **List** (via list comprehension filtering `[b for b in books if b["available"]]`) + **Dictionary** fields + **String** f-strings/`join()` formatting. |
| **Processing Steps** | 1. Filter `books` using a list comprehension for `book["available"] == True`.<br>2. Check if the filtered list is empty.<br>3. If empty, display `"No books found in the catalogue."`<br>4. Otherwise, format header and aligned rows with f-strings and print. |

---

## Problem 4: Remove Duplicate Book Categories *(Unit 2 Reference Pattern)*

| Analysis Dimension | Details |
|---|---|
| **Inputs** | A list of category strings extracted from every book record (containing repeated categories such as `"Fiction"`, `"Sci-Fi"`, `"Fiction"`). |
| **Expected Output** | A collection containing each distinct category exactly once. |
| **Required Data** | The `category` field from every book record in the catalogue. |
| **Appropriate Data Structure** | **Set** (`set`) — because sets automatically discard duplicate values in O(1) average lookup time. |
| **Processing Steps** | 1. Collect all `book["category"]` strings into a list `all_categories`.<br>2. Convert the list into a set: `unique_categories = set(all_categories)`.<br>3. Display the sorted unique categories. |

---

## Problem 5: Maintain Author Information

| Analysis Dimension | Details |
|---|---|
| **Inputs** | Author name strings across stored books and search queries for a specific author (`author_name`). |
| **Expected Output** | (a) A deduplicated roster of all library authors, and (b) all book records written by a requested author (or `"No books found for this author"`). |
| **Required Data** | The `author` field of every book dictionary. |
| **Appropriate Data Structure** | **Set** (for the unique author roster without duplicates) + **List** (for ordered matching book records and full per-book author list). |
| **Processing Steps** | 1. For unique authors, build a set comprehension `{book["author"] for book in books}`.<br>2. For author lookup, clean and lowercase `author_name`.<br>3. Traverse `books` and collect every dictionary matching the author.<br>4. Display matching books or `"No books found for this author"`. |

---

## Problem 6: Count the Number of Books Available

| Analysis Dimension | Details |
|---|---|
| **Inputs** | The master list of book dictionaries (`books`). |
| **Expected Output** | An integer count of books whose `available` field is `True` (plus total and borrowed counts in summary view). |
| **Required Data** | The boolean `available` field in each book record. |
| **Appropriate Data Structure** | **List** of **Dictionaries** (traversed with a counter loop or comprehension). |
| **Processing Steps** | 1. Initialize `count = 0`.<br>2. For each book dictionary in `books`:<br>&nbsp;&nbsp;&nbsp;&nbsp;If `book["available"]` is `True`, increment `count` by 1.<br>3. Return and display `count`. |

---

## Problem 7: Organize Books According to Genre

| Analysis Dimension | Details |
|---|---|
| **Inputs** | The master list of book dictionaries (`books`). |
| **Expected Output** | Books grouped cleanly under each genre/category heading (e.g., `Fiction -> [...]`, `Programming -> [...]`, `Sci-Fi -> [...]`). |
| **Required Data** | Each book's `category` key and complete book dictionary. |
| **Appropriate Data Structure** | **Dictionary of Lists** (`dict[str, list[dict]]`) where each key is a unique genre string and each value is a list of book dictionaries in that genre. |
| **Processing Steps** | 1. Initialize an empty dictionary `grouped = {}`.<br>2. Traverse each book in `books` and read `category = book["category"]`.<br>3. Call `grouped.setdefault(category, []).append(book)`.<br>4. Sort dictionary keys alphabetically and display each genre section. |

---

## Problem 8: Maintain Complete Book Information Using Dictionaries

| Analysis Dimension | Details |
|---|---|
| **Inputs** | Book fields (`book_id`, `title`, `author`, `publisher`, `category`, `isbn`, `publication`, `available`, `price`, `shelf_number`) and update/borrow/return/withdraw requests. |
| **Expected Output** | Structured key-value records supporting instant lookup (`get()`), partial updates (`update()`), field/record removal (`pop()`, `popitem()`), and formatted reporting (`items()`). |
| **Required Data** | All descriptive, availability, pricing, shelf, and immutable tuple attributes for each book. |
| **Appropriate Data Structure** | **Dictionary** (`dict`) for each individual book record, nested inside a master **Dictionary** (`catalogue`) keyed by `book_id`. |
| **Processing Steps** | 1. Construct a dictionary with standardized keys for each book.<br>2. Index each record in `catalogue[book_id]`.<br>3. Use `get()` for safe reads, `update()` for field/availability edits, `pop()` for withdrawal, and `items()` to generate reports. |
