import requests

URL = "https://openlibrary.org/search.json" # API Endpoint
FIELDS = "title,author_name,first_publish_year,subject,number_of_pages_median"

def fetch_books(search_type, term):
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    params = {search_type: term, "fields": FIELDS, "limit": 100}    
    try:
        response = requests.get(URL, params=params, timeout=15)
        response.raise_for_status()
        return response.json().get("docs", [])
    except ValueError:
        print("The server sent back data that couldn't be read.")
    except requests.exceptions.RequestException as error:
        print(f"Error: could not fetch data. {error}")
        return []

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


def show_books(books):
	if not books:
		print("No books found.")
		return
	print(f"\n{'Title':<45}{'Year':<6} Pages")
	print("-" * 58)
	for book in books:
		print(f"{book['title'][:45]:[<45}"
			f"{book['year'] or 'N/A':<6}{book['pages'] or 'N/A'}")
	print(f"\n{len(books)} books(s)")

def show_details(book):
	print(f"\nTitle:    {book['title']}")
	print(f"Author:     {book['author']}")
	print(f"Year:       {book['year'] or 'N/A'}")
	print(f"Pages:      {book['pages'] or 'N/A'}")
	print(f"Subjects:   {','.join(book['subjects'][:5]) or 'N/A'}")

def search():
	search_type = input("Search by author, title, or subject?").strip().lower()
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
	return parse_books(docs)


def main():
	"""Print results of parse_books()"""
	docs = fetch_books("author", "tolkien")
	if not docs:
		print("No data to test.")
		return
	books = parse_books(docs)
	print("Raw:", len(docs), "Parsed:", len(books))
	print("\nRaw first record:", docs[0])
	show_details(books[0])
	show_books(books[:5])	

if __name__ == "__main__":
    main()
