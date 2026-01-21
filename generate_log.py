from datetime import datetime
import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data(url: str) -> dict:
    """Fetch JSON from a public API using requests."""
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException:
        return {}


def write_log(post: dict) -> str:
    """Write a log summary to a dated text file. Returns filename."""
    log_data = ["User logged in", "User updated profile", "Report exported"]
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    title = post.get("title", "No title found")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Run Timestamp: {timestamp}\n")
        f.write(f"Fetched Post Title: {title}\n\n")
        f.write("Local Log Events:\n")
        for entry in log_data:
            f.write(f"- {entry}\n")

    return filename


def main() -> None:
    post = fetch_data(API_URL)
    filename = write_log(post)
    print(f"Log written to {filename}")


if __name__ == "__main__":
    main()
