import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url, saved_files):
    """
    Fetch a single image from a URL and save it into the Fetched_Images folder.
    Prevents duplicates and checks headers before saving.
    """
    try:
        # Fetch image with respectful timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise error for bad HTTP responses

        # Check headers (ensure it's an image)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (Not an image): {url}")
            return None

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL doesn’t contain a filename
            filename = "downloaded_image.jpg"

        # Generate a hash of the content to avoid duplicates
        file_hash = hashlib.md5(response.content).hexdigest()
        if file_hash in saved_files:
            print(f"✗ Duplicate skipped: {filename}")
            return None

        # Save file
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, "wb") as f:
            f.write(response.content)

        # Remember hash
        saved_files.add(file_hash)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filepath

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

    return None


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory if not exists
    os.makedirs("Fetched_Images", exist_ok=True)

    # Ask user for one or more URLs
    urls = input("Please enter one or more image URLs (separate with spaces): ").split()

    saved_files = set()  # To track duplicates
    for url in urls:
        fetch_image(url.strip(), saved_files)

    print("\nConnection strengthened. Community enriched.")
    print("Remember: I am because we are. 🌍")


if __name__ == "__main__":
    main()
