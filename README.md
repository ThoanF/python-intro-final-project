# Open Library Book Search CLI

A command-line tool that searches the [Open Library](https://openlibrary.org/developers/api) API for books by author, title, or subject, then lets you filter, explore, and chart the results.

Final project for Code the Dream's Intro to Python course.

**Extension track chosen: Option A (Data Visualization)**

## Features

- **Search** books by author, title, or subject (up to 100 results)
- **Filter** results by decade (e.g. 1950 shows books from 1950-1959)
- **Look up** a title to see its author, year, page count, and subjects
- **Chart** the number of books published per decade and save it as a PNG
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
- `matplotlib` library

Standard library modules used: `os` (creating the output folder and building file paths) and `datetime` (stamping the chart with the date it was generated).

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/ThoanF/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the program:

   ```bash
   python main.py
   ```

## Example Usage

```
1) New Search
2) Filter by decade
3) Look up a title
4) Chart books per decade
5) Quit
Choose 1-5: 1
Search by author, title, or subject? author
Enter the author: tolkien
```

The program then prints a table of titles, years, and page counts. Choose 2 to narrow the results by decade, 3 to see details for one book, or 4 to save a bar chart of the current results to `charts/books_per_decade.png`.

## Project Structure

| Function                          | Purpose                                                          |
| --------------------------------- | ---------------------------------------------------------------- |
| `fetch_books()`                   | Calls the API and returns the raw results                        |
| `parse_books()`                   | Extracts the needed fields into a list of dictionaries           |
| `filter_by_decade()`              | Returns books published in a given decade                        |
| `find_by_title()`                 | Finds books whose title contains the given text                  |
| `count_by_decade()`               | Counts books per decade (including empty decades) for the chart  |
| `plot_decade_chart()`             | Builds the bar chart with matplotlib and saves it as a PNG       |
| `show_books()` / `show_details()` | Display results in the terminal                                  |
| `search()` / `main()`             | Handle user input and the menu loop                              |

Generated charts are saved in the `charts/` folder.

## Error Handling

- Network failures and bad status codes show a friendly message instead of a traceback
- Invalid menu choices, empty searches, and non-numeric decades are rejected with a prompt to try again
- Missing data (like an unknown year or page count) displays as `N/A`
- Charting before running a search, or with no usable publication years, shows a message instead of crashing

## Visualization

![Books published per decade](charts/books_per_decade.png)

This chart answers the question: **which decades produced the most books for the search - author: tolkien?
Publication peaks in the 1980s with 20+ books, while earlier decades have very few.
The main takeaway is most of this author's catalog was first published in one burst of activity.
I chose a bar chart because decades are categories and I am comparing counts between them, so bar height makes the biggest and smallest decades easy to spot.
Note that results are capped at 100 books per search and `first_publish_year` ignores later reprints, so the chart reflects first publications within those results only.
