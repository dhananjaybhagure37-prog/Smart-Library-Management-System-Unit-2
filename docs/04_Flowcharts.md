# Deliverable 4: Flowchart Collection

**Project:** Smart Library Management System – Unit 2  

Every flowchart uses standard notation:
- **Rounded Capsule (Green/Red):** Start / Stop terminals
- **Parallelogram (Blue):** Input / Output (`READ` / `DISPLAY`)
- **Rectangle (Purple):** Processing step
- **Diamond (Amber):** Decision branch (`Yes` / `No`)

High-resolution PNG images are stored in [docs/images/](images/) and paired below with Mermaid definitions.

---

## 1. Add a New Book

![Flowchart 1: Add a New Book](images/flowchart_01_add_book.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ book_id, title, author, category, isbn, price/]
    B --> C{Book ID already in catalogue?}
    C -- Yes --> D[/DISPLAY "Book already exists"/]
    C -- No --> E{Inputs & ISBN-13 valid?}
    E -- No --> F[/DISPLAY "Invalid input error"/]
    E -- Yes --> G[Create book dict with ISBN tuple & store in list + catalogue]
    G --> H[/DISPLAY "Book added successfully"/]
    D & F & H --> Z([STOP])
```

---

## 2. Search for a Book by Title

![Flowchart 2: Search for a Book by Title](images/flowchart_02_search_by_title.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ search_title/]
    B --> C[SET matches = empty list & lowercase query]
    C --> D{More books in library?}
    D -- Yes --> E{query in book title?}
    E -- Yes --> F[APPEND book to matches]
    F --> D
    E -- No --> D
    D -- No --> G{len matches == 0?}
    G -- Yes --> H[/DISPLAY "Book Not Found"/]
    G -- No --> I[/DISPLAY matching books/]
    H & I --> Z([STOP])
```

---

## 3. Update Book Details

![Flowchart 3: Update Book Details](images/flowchart_03_update_book.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ book_id/]
    B --> C{book_id in catalogue?}
    C -- No --> D[/DISPLAY "Book Not Found"/]
    C -- Yes --> E[/READ field_to_update, new_value/]
    E --> F{Field & new_value valid?}
    F -- No --> G[/DISPLAY "Invalid field or value"/]
    F -- Yes --> H[catalogue book_id update & sync lists]
    H --> I[/DISPLAY "Book updated"/]
    D & G & I --> Z([STOP])
```

---

## 4. Remove Duplicate Categories

![Flowchart 4: Remove Duplicate Categories](images/flowchart_04_remove_duplicate_categories.png)

```mermaid
flowchart TD
    A([START]) --> B[CREATE empty list all_categories]
    B --> C{More books in library?}
    C -- Yes --> D[APPEND book category to all_categories]
    D --> C
    C -- No --> E[SET unique_categories = set all_categories]
    E --> F[/DISPLAY sorted unique_categories/]
    F --> Z([STOP])
```

---

## 5. Count Available Books

![Flowchart 5: Count Available Books](images/flowchart_05_count_available_books.png)

```mermaid
flowchart TD
    A([START]) --> B[SET available_count = 0]
    B --> C{More books in library?}
    C -- Yes --> D{book available == True?}
    D -- Yes --> E[available_count = available_count + 1]
    E --> C
    D -- No --> C
    C -- No --> F[/DISPLAY available_count/]
    F --> Z([STOP])
```

---

## 6. Find Books by Author

![Flowchart 6: Find Books by Author](images/flowchart_06_find_by_author.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ author_name/]
    B --> C[SET matches = empty list & normalize query]
    C --> D{More books in library?}
    D -- Yes --> E{author_name in book author?}
    E -- Yes --> F[APPEND book to matches]
    F --> D
    E -- No --> D
    D -- No --> G{len matches == 0?}
    G -- Yes --> H[/DISPLAY "No books found for this author"/]
    G -- No --> I[/DISPLAY matching books/]
    H & I --> Z([STOP])
```

---

## 7. Sort Books Alphabetically

![Flowchart 7: Sort Books Alphabetically](images/flowchart_07_sort_books_alphabetically.png)

```mermaid
flowchart TD
    A([START]) --> B{Is library empty?}
    B -- Yes --> C[/DISPLAY "No books in library"/]
    B -- No --> D[Extract titles list]
    D --> E[Sort titles alphabetically using str.lower]
    E --> F[/DISPLAY sorted titles or records/]
    C & F --> Z([STOP])
```

---

## 8. Borrow & Return Book (Availability Management)

![Flowchart 8: Borrow & Return Book](images/flowchart_08_borrow_return_book.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ action borrow/return AND book_id/]
    B --> C{book_id in catalogue?}
    C -- No --> D[/DISPLAY "Book Not Found"/]
    C -- Yes --> E{action == borrow?}
    E -- Yes --> F{book available == True?}
    F -- Yes --> G[Set available = False & add member_id to Set]
    F -- No --> H[/DISPLAY "Out of stock"/]
    E -- No --> I{book available == False?}
    I -- Yes --> J[Set available = True & sync lists]
    I -- No --> K[/DISPLAY "Already in stock"/]
    D & G & H & J & K --> Z([STOP])
```

---

## 9. Main Menu Application Loop

![Flowchart 9: Main Menu Application Loop](images/flowchart_09_main_menu_workflow.png)

```mermaid
flowchart TD
    A([START]) --> B[Load books_sample.json & readers_sample.json]
    B --> C[/DISPLAY Main Menu 0-13 & READ choice/]
    C --> D{choice == '0'?}
    D -- Yes --> E[/DISPLAY "Goodbye!"/]
    E --> Z([STOP])
    D -- No --> F[Dispatch CRUD / Search / Set Dedup / Author / Sort / Reports]
    F --> C
```
