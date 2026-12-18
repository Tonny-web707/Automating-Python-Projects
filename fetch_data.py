
import requests


def fetch_data():
    """Retrieve a sample post from a public API."""

    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return {}


def save_data(post):
    """Save retrieved API information to a text file."""

    if not post:
        print("No data available to save.")
        return

    with open("api_data.txt", "w", encoding="utf-8") as file:
        file.write(f"Post ID: {post.get('id')}\n")
        file.write(f"User ID: {post.get('userId')}\n")
        file.write(f"Title: {post.get('title')}\n")
        file.write(f"Body: {post.get('body')}\n")

    print("API data successfully saved to api_data.txt")


def main():
    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title"))
        save_data(post)


if __name__ == "__main__":
    main()
