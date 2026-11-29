# Deliverable 3: Algorithm Design Document

**Project:** Smart Library Management System – Unit 2  

Every algorithm below is written in plain, numbered natural-language steps before implementation, with no Python syntax.

---

## Algorithm 1: Add a New Book
1. Start.
2. Accept `book_id`, `title`, `author`, `category`, `isbn`, `price`, `publisher`, and `shelf_number` from the user.
3. Clean leading and trailing spaces from all text inputs and convert the title and category into consistent title case.
4. Check whether `book_id` is empty or already exists in the library catalogue.
5. If `book_id` is empty or already exists, display an error message and stop.
6. Validate that `price` is a non-negative number and that `isbn` contains 13 valid digits.
7. If any validation fails, display an error message and stop.
8. Pack the ISBN prefix and code into an immutable ISBN pair and publication details into an immutable publication group.
9. Create a new complete book record with availability set to True.
10. Store the record in both the master book list and the ID-indexed catalogue, then update the available titles list.
11. Display `"Book added successfully"` and stop.

---

## Algorithm 2: Search for a Book by Title
1. Start.
2. Accept the search title keyword from the user.
3. Clean extra spaces and convert the search text to lowercase.
4. Initialize an empty list of matching records.
5. If the search keyword is blank or the catalogue is empty, skip searching.
6. For each book record in the library collection:
   - Convert the stored book title to lowercase.
   - If the search keyword matches or appears inside the stored title, add that book record to the matches list.
7. After checking all records, test whether the matches list is empty.
8. If empty, display `"Book Not Found"`.
9. Otherwise, display all matching book records.
10. Stop.

---

## Algorithm 3: Update Book Details
1. Start.
2. Accept the `book_id` of the record to update.
3. Look up `book_id` in the catalogue.
4. If the record does not exist, display `"Book Not Found"` and stop.
5. Accept the field name to change and the new value.
6. Validate that the field name is permitted and that the new value satisfies formatting or numeric rules.
7. If invalid, display an error message and stop.
8. Overwrite the specified field in the book record and refresh the derived available and borrowed title lists.
9. Display `"Book updated successfully"` and stop.

---

## Algorithm 4: Remove Duplicate Categories
1. Start.
2. Initialize an empty list named `all_categories`.
3. For each book record in the library collection:
   - Read its `category` value and append it to `all_categories`.
4. Convert `all_categories` into a unique set so all duplicate category names are discarded automatically.
5. Sort the unique categories for clean display.
6. Display the unique categories and stop.

---

## Algorithm 5: Count Available Books
1. Start.
2. Set a counter `available_count` to zero.
3. For each book record in the library collection:
   - Check if the book's availability flag is True.
   - If True, increase `available_count` by one.
4. Display `available_count` and stop.

---

## Algorithm 6: Find Books by Author
1. Start.
2. Accept the author's name from the user.
3. Clean spaces and convert the author query to lowercase.
4. Initialize an empty list `matches`.
5. For each book record in the library collection:
   - Compare the lowercase stored author against the query.
   - If they match, append the book record to `matches`.
6. If `matches` is empty, display `"No books found for this author"`.
7. Otherwise, display every book record in `matches`.
8. Stop.

---

## Algorithm 7: Sort Books Alphabetically
1. Start.
2. Check whether the library collection is empty.
3. If empty, display `"No books found in the catalogue"` and stop.
4. Extract book titles (or copy the book records) into a sortable list.
5. Sort the list alphabetically by comparing titles in lowercase so capitalization differences do not disturb order.
6. Display the sorted list and stop.

---

## Algorithm 8: Borrow and Return a Book
1. Start.
2. Accept the action (`borrow` or `return`) and the target `book_id`.
3. Look up `book_id` in the catalogue.
4. If not found, display `"Book Not Found"` and stop.
5. If the action is `borrow`:
   - Check if the book is currently available.
   - If available, mark its availability as False, optionally register the borrower's member ID in the unique member set, refresh availability lists, and display confirmation.
   - Otherwise, display an unavailable / out-of-stock message.
6. If the action is `return`:
   - Check if the book is currently marked as borrowed (not available).
   - If borrowed, mark its availability as True, refresh availability lists, and display return confirmation.
   - Otherwise, display a message stating the book is already in the library.
7. Stop.

---

## Algorithm 9: Remove / Withdraw a Book
1. Start.
2. Accept the `book_id` to withdraw permanently.
3. Look up and remove the record from the ID-indexed catalogue.
4. If no matching record existed, display `"Book Not Found"` and stop.
5. Remove the record from the master library list and refresh availability lists.
6. Display a removal confirmation message and stop.

---

## Algorithm 10: Organize Books by Genre & Display Available Books
1. Start.
2. Initialize an empty genre grouping map.
3. For each book record in the library collection:
   - Read the book's category.
   - If the category is not yet a key in the map, create an empty list for it.
   - Append the book record to that category's list.
4. Sort category headings alphabetically and display each genre along with its books.
5. Separately filter records where availability is True to display only currently available books.
6. Stop.
