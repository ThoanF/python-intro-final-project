import requests
import os
from datetime import datetime
import matplotlib.pyplot as plt

URL = "https://openlibrary.org/search.json" # API Endpoint
FIELDS = "title,author_name,first_publish_year,subject,number_of_pages_median"

def fetch_books(search_type, term):
    """Fetch data from the API. Returns the raw JSON response, or None  on failure."""
    params = {search_type: term, "fields": FIELDS, "limit": 100}    
    try:
        response = requests.get(URL, params=params, timeout=15)
        response.raise_for_status()
        return response.json().get("docs", [])
    except ValueError:
        print("The server sent back data that couldn't be read.")
    except requests.exceptions.RequestException as error:
        print(f"Error: could not fetch data. {error}")
        return None

def parse_books(docs):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    books = []
    for doc in docs:
        books.append({
            "title":doc.get("title", "Unknown title"),
            "author":", ".join(doc.get("author_name", ["Unknown"])),
            "year":doc.get("first_publish_year"),
            "pages":doc.get("number_of_pages_median"),
            "subjects":doc.get("subject",[]),
        })
    return books


def filter_by_decade(books, decade):
    """Print results to the terminal in a readable format."""
    return [b for b in books if b["year"] and decade <= b["year"] <= decade + 9]


def find_by_title(books, text):
    return [b for b in books if text.lower() in b["title"].lower()]


def count_by_decade(books):
    """Count books per decade. Returns a list of {"decade", "count"} dicts."""
    counts = {}
    for book in books:
        if book["year"]:
            decade = book["year"] // 10 * 10
            counts[decade] = counts.get(decade, 0) + 1

    if not counts:
        return []

    return [
        {"decade": f"{d}s", "count": counts.get(d, 0)}
        for d in range(min(counts), max(counts) + 1, 10)
    ]

def plot_decade_chart(records, search_label, folder="charts", filename="books_per_decade.png"):
    """Save a bar chart of books per decade as a PNG. Returns the path."""
    if not records:
        print("No publication years available to chart.")
        return None

    labels = [r["decade"] for r in records]
    values = [r["count"] for r in records]

    plt.figure(figsize=(10, 6))
    plt.bar(labels, values, color="steelblue")
    plt.title(f"Which Decades Produced the Most Books? ({search_label})")
    plt.xlabel("Decade of first publication")
    plt.ylabel("Number of books")
    plt.xticks(rotation=45, ha="right")
    plt.figtext(0.99, 0.01, f"Generated {datetime.now():%Y-%m-%d}", ha="right", fontsize=8, color="gray")
    plt.tight_layout(rect=[0, 0.03, 1, 1])

    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, filename)
    plt.savefig(path, dpi=150)
    plt.close()

    print(f"Chart saved to {path}")
    return path 


def show_books(books):
	if not books:
		print("No books found.")
		return
	print(f"\n{'Title':<45}{'Year':<6} Pages")
	print("-" * 58)
	for book in books:
		print(f"{book['title'][:45]:<45}"
			f"{book['year'] or 'N/A':<6}{book['pages'] or 'N/A'}")
	print(f"\n{len(books)} books(s)")

def show_details(book):
	print(f"\nTitle:    {book['title']}")
	print(f"Author:     {book['author']}")
	print(f"Year:       {book['year'] or 'N/A'}")
	print(f"Pages:      {book['pages'] or 'N/A'}")
	print(f"Subjects:   {','.join(book['subjects'][:5]) or 'N/A'}")

def search():
	search_type = input("Search by author, title, or subject? ").strip().lower()
	if search_type not in ("author", "title", "subject"):
		print("Please type author, title, or subject.")
		return None
	term = input(f"Enter the {search_type}: ").strip()
	if not term:
		print("Search can't be empty.")
		return None
	docs = fetch_books(search_type, term)
	if docs is None:
		return None
	return parse_books(docs), f"{search_type}: {term}"


def main():
	"""CLI interaction"""
	books = []
	label = ""
	while True:
		print("\n1) New Search")
		print("2) Filter by decade")
		print("3) Look up a title")
		print("4) Chart books per decade")
		print("5) Quit")
		choice = input("Choose 1-5: ").strip()

		if choice == "1":
			results = search()
			if results is not None:
				books, label = results
				show_books(books)
		
		elif choice == "2":
			if not books:
				print("Run a search with results first.")
				continue
			try:
				year = int(input("Decade (e.g. 1950): "))
			except ValueError:
				print("Please enter a number.")
				continue
			show_books(filter_by_decade(books, year // 10 * 10))

		elif choice == "3":
			if not books:
				print("Run a search with results first.")
				continue
			text = input("Title contains: ").strip()
			matches = find_by_title(books, text)
			if matches:
				show_details(matches[0])
			else:
				print("No match in your results.")

		elif choice == "4":
			if not books:
				print("Run a search with results first.")
				continue
			plot_decade_chart(count_by_decade(books), label)

		elif choice == "5":
			print("Goodbye!")
			break
	
		else:
			print("please choose 1-5.")

if __name__ == "__main__":
    main()
