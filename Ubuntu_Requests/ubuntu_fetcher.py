
import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """
    Extract filename from the URL.
    If not present, generate a unique one using a hash.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:
        # Generate unique filename based on URL hash
        filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"
    
    return filename

def fetch_image(url, folder="Fetched_Images"):
    """
    Fetch an image from the given URL and save it in the specified folder.
    Handles duplicates, errors, and organizes images respectfully.
    """
    try:
        # Ensure directory exists
        os.makedirs(folder, exist_ok=True)

        # Fetch the image with a user-agent header
        headers = {"User-Agent": "UbuntuFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        # Check content-type to ensure it's an image
        if "image" not in response.headers.get("Content-Type", ""):
            print(f"✗ The URL does not point to an image: {url}")
            return

        # Extract filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(folder, filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠ Skipping duplicate: {filename}")
            return

        # Save file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs (comma-separated)
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
