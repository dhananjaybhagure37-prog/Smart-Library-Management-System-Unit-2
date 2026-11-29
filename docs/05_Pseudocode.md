# Deliverable 5: Pseudocode Document

**Project:** Smart Library Management System – Unit 2  

Each pseudocode block below bridges the corresponding flowchart (`04_Flowcharts.md`) and Python implementation (`src/`).

---

## 1. Add a New Book

```text
START
    READ book_id, title, author, category, isbn, price, publisher, shelf_number
    CLEAN whitespace on text fields
    NORMALIZE title AND category TO Title Case

    IF book_id IS empty OR book_id EXISTS IN catalogue THEN
        DISPLAY "Book already exists"
        STOP
    END IF

    IF price < 0 OR isbn IS NOT valid 13-digit ISBN THEN
        DISPLAY "Invalid input error"
        STOP
    END IF

    PACK isbn_tuple = (prefix, code)
    PACK publication_tuple = (year, edition, publisher)
    CREATE book_record = {book_id, title, author, publisher, category,
                          isbn: isbn_tuple, publication: publication_tuple,
                          available: True, price, shelf_number}

    SET catalogue[book_id] = book_record
    APPEND book_record TO books
    SYNC available_titles AND borrowed_titles
    DISPLAY "Book added successfully"
STOP
```

---

## 2. Search for a Book by Title

```text
START
    READ search_title
    SET query = LOWERCASE(TRIM(search_title))
    CREATE empty list matches

    IF query IS NOT empty THEN
        FOR EACH book IN books
            IF query IN LOWERCASE(book["title"]) THEN
                APPEND book TO matches
            END IF
        END FOR
    END IF

    IF LENGTH(matches) == 0 THEN
        DISPLAY "Book Not Found"
    ELSE
        DISPLAY matches
    END IF
STOP
```

---

## 3. Update Book Details

```text
START
    READ book_id
    SET norm_id = UPPERCASE(TRIM(book_id))

    IF norm_id NOT IN catalogue THEN
        DISPLAY "Book Not Found"
        STOP
    END IF

    READ field_to_update, new_value

    IF field_to_update NOT IN allowed_fields OR new_value IS invalid THEN
        DISPLAY "Invalid field or value"
        STOP
    END IF

    UPDATE catalogue[norm_id] WITH {field_to_update: sanitized(new_value)}
    SYNC available_titles AND borrowed_titles
    DISPLAY "Book updated successfully"
STOP
```

---

## 4. Remove Duplicate Categories

```text
START
    CREATE empty list all_categories

    FOR EACH book IN books
        APPEND book["category"] TO all_categories
    END FOR

    SET unique_categories = SET(all_categories)
    DISPLAY SORTED(unique_categories)
STOP
```

---

## 5. Count Available Books

```text
START
    SET available_count = 0

    FOR EACH book IN books
        IF book["available"] == True THEN
            available_count = available_count + 1
        END IF
    END FOR

    DISPLAY available_count
STOP
```

---

## 6. Find Books by Author

```text
START
    READ author_name
    SET query = LOWERCASE(TRIM(author_name))
    CREATE empty list matches

    IF query IS NOT empty THEN
        FOR EACH book IN books
            IF query IN LOWERCASE(book["author"]) THEN
                APPEND book TO matches
            END IF
        END FOR
    END IF

    IF LENGTH(matches) == 0 THEN
        DISPLAY "No books found for this author"
    ELSE
        DISPLAY matches
    END IF
STOP
```

---

## 7. Sort Books Alphabetically

```text
START
    IF LENGTH(books) == 0 THEN
        DISPLAY "No books found in the catalogue"
        STOP
    END IF

    CREATE list titles = [book["title"] FOR EACH book IN books]
    SORT titles IN PLACE BY LOWERCASE(title)
    DISPLAY titles
STOP
```

---

## 8. Borrow and Return a Book

```text
START
    READ action, book_id
    SET norm_id = UPPERCASE(TRIM(book_id))

    IF norm_id NOT IN catalogue THEN
        DISPLAY "Book Not Found"
        STOP
    END IF

    IF action == "borrow" THEN
        IF catalogue[norm_id]["available"] == True THEN
            SET catalogue[norm_id]["available"] = False
            IF member_id PROVIDED THEN
                ADD member_id TO member_ids SET
            END IF
            SYNC available_titles AND borrowed_titles
            DISPLAY "Book issued successfully"
        ELSE
            DISPLAY "Book is currently unavailable"
        END IF
    ELSE IF action == "return" THEN
        IF catalogue[norm_id]["available"] == False THEN
            SET catalogue[norm_id]["available"] = True
            SYNC available_titles AND borrowed_titles
            DISPLAY "Book returned successfully"
        ELSE
            DISPLAY "Book is already marked available"
        END IF
    END IF
STOP
```

---

## 9. Remove / Withdraw a Book

```text
START
    READ book_id
    SET norm_id = UPPERCASE(TRIM(book_id))

    IF norm_id NOT IN catalogue THEN
        DISPLAY "Book Not Found"
        STOP
    END IF

    SET removed = POP norm_id FROM catalogue
    FILTER books TO EXCLUDE norm_id
    SYNC available_titles AND borrowed_titles
    DISPLAY "Book removed successfully"
STOP
```

---

## 10. Organize Books by Genre & Main Menu Loop

```text
START
    LOAD sample books AND readers FROM data files
    LOOP FOREVER
        DISPLAY Menu Options 0..13
        READ choice
        IF choice == "0" THEN
            DISPLAY "Goodbye!"
            EXIT LOOP
        ELSE IF choice == "1" THEN
            DISPLAY all books
        ELSE IF choice == "2" THEN
            CALL AddBook
        ELSE IF choice == "3" THEN
            CALL SearchByTitle
        ELSE IF choice == "4" THEN
            CALL UpdateBookDetails
        ELSE IF choice == "5" THEN
            CALL RemoveDuplicateCategories
        ELSE IF choice == "6" THEN
            CALL CountAvailableBooks
        ELSE IF choice == "7" THEN
            CALL FindBooksByAuthor
        ELSE IF choice == "8" THEN
            CALL SortBooksAlphabetically
        ELSE IF choice == "9" THEN
            CALL BorrowOrReturnBook
        ELSE IF choice == "10" THEN
            GROUP books BY category INTO dict AND DISPLAY
        ELSE IF choice == "11" THEN
            COMPUTE Set Union, Intersection, Difference on reader_groups
        ELSE IF choice == "12" THEN
            RUN all 5 data structure demos
        ELSE IF choice == "13" THEN
            DISPLAY full integrated report
        ELSE
            DISPLAY "Invalid choice"
        END IF
    END LOOP
STOP
```
