import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_post():
    """Fetch a sample post from the JSONPlaceholder public API."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        return {"error": f"API request failed: {error}"}
