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


def main():
	"""Examine if the API is returning data with sample fields author and tolkien"""
	books = fetch_books("author", "tolkien")
	print("Books returned:", len(books))
	print(books[:2])

if __name__ == "__main__":
    main()
