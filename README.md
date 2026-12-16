# Open Library Book Search CLI

A command-line tool that searches the [Open Library](https://openlibrary.org/developers/api) API for books by author, title, or subject, then lets you filter and explore the results.

Final project for Code the Dream's Intro to Python course.

## Features

- **Search** books by author, title, or subject (up to 100 results)
- **Filter** results by decade (e.g. 1950 shows books from 1950–1959)
- **Look up** a title to see its author, year, page count, and subjects
- Clear error messages for network problems, bad input, and missing data

## API

This project uses the **Open Library Search API**:

```
https://openlibrary.org/search.json
```

No API key is required. The program requests these fields: title, author name, first publish year, subjects, and median page count.

## Requirements

- Python 3.8 or newer
- `requests` library

## How to Run

1. Clone the repository:
   ```
   git clone https://github.com/ThoanF/python-intro-final-project.git
   cd python-intro-final-project
   ```
2. Install the dependency:
   ```
   pip install -r requirements.txt
   ```
3. Run the program:
   ```
   python main.py
   ```

## Example Usage

```
1) New Search
2) Filter by decade
3) Look up a title
4) Quit
Choose 1-4: 1
Search by author, title, or subject? author
Enter the author: tolkien
```

The program then prints a table of titles, years, and page counts. Choose 2 to narrow the results by decade, or 3 to see details for one book.

## Project Structure

| Function | Purpose |
|---|---|
| `fetch_books()` | Calls the API and returns the raw results |
| `parse_books()` | Extracts the needed fields into a list of dictionaries |
| `filter_by_decade()` | Returns books published in a given decade |
| `find_by_title()` | Finds books whose title contains the given text |
| `show_books()` / `show_details()` | Display results in the terminal |
| `search()` / `main()` | Handle user input and the menu loop |

## Error Handling

- Network failures and bad status codes show a friendly message instead of a traceback
- Invalid menu choices, empty searches, and non-numeric decades are rejected with a prompt to try again
- Missing data (like an unknown year or page count) displays as `N/A`

## Extension Track

_To be completed in Week 11: Option A (Visual Analysis) or Option B (Data Pipeline), with a short explanation of the choices made._
