import requests
from bs4 import BeautifulSoup

def scrape_web(url, tag, css_class=None, css_id=None):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # raises error for bad status codes
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    # Build search parameters
    search_params = {}
    if css_class:
        search_params["class_"] = css_class
    if css_id:
        search_params["id"] = css_id

    elements = soup.find_all(tag, **search_params)
    results = [el.get_text(strip=True) for el in elements if el.get_text(strip=True)]

    return results


if __name__ == "__main__":
    print("\n--- General Web Scraper ---")
    url = input("Enter URL: ").strip()
    tag = input("Enter HTML tag (e.g. h1, p, a, div): ").strip()
    css_class = input("Enter CSS class (optional): ").strip() or None
    css_id = input("Enter CSS id (optional): ").strip() or None

    data = scrape_web(url, tag, css_class, css_id)

    if data:
        print(f"\n--- Results from {url} ---")
        for idx, text in enumerate(data, start=1):
            print(f"{idx}. {text}")
    else:
        print("No data found.")
1