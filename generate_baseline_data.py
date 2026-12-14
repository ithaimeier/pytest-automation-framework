"""
Script to generate baseline data files from API.
Run this to create/update expected content files for UI tests.

Usage: python generate_baseline_data.py
"""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from utils.api_client import APIClient
from utils.file_helper import FileHelper
from config.config import config


def generate_baseline_data():
    """Generate baseline data files from API responses"""

    file_helper = FileHelper()

    with APIClient() as client:
        print("Generating baseline data files...")

        # Generate Posts baseline (first 3 items)
        print("Fetching posts...")
        posts_response = client.get(config.ENDPOINTS['posts'])
        if posts_response.status_code == 200:
            posts = posts_response.json()[:3]  # Get first 3
            file_helper.write_json('test_data/expected_posts.json', posts)
            print(f"✓ Generated expected_posts.json with {len(posts)} items")

        # Generate Comments baseline (first 3 items)
        print("Fetching comments...")
        comments_response = client.get(config.ENDPOINTS['comments'])
        if comments_response.status_code == 200:
            comments = comments_response.json()[:3]  # Get first 3
            file_helper.write_json('test_data/expected_comments.json', comments)
            print(f"✓ Generated expected_comments.json with {len(comments)} items")

        # Generate Albums baseline (first 3 items)
        print("Fetching albums...")
        albums_response = client.get(config.ENDPOINTS['albums'])
        if albums_response.status_code == 200:
            albums = albums_response.json()[:3]  # Get first 3
            file_helper.write_json('test_data/expected_albums.json', albums)
            print(f"✓ Generated expected_albums.json with {len(albums)} items")

    print("\n✅ Baseline data generation complete!")
    print("Files created in test_data/ directory")


if __name__ == "__main__":
    generate_baseline_data()