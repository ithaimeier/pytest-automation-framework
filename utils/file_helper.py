"""
File helper utility for reading test data files.
Supports JSON and other formats for expected content validation.
"""
import json
import os
from typing import Any, Dict, List
from pathlib import Path


class FileHelper:
    """Helper class for file operations in tests"""

    @staticmethod
    def get_project_root() -> Path:
        """Get the project root directory"""
        return Path(__file__).parent.parent

    @staticmethod
    def read_json(file_path: str) -> Any:
        """
        Read and parse a JSON file

        Args:
            file_path: Relative path to JSON file from project root

        Returns:
            Parsed JSON data (dict, list, etc.)
        """
        root = FileHelper.get_project_root()
        full_path = root / file_path

        if not full_path.exists():
            raise FileNotFoundError(f"File not found: {full_path}")

        with open(full_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    @staticmethod
    def read_expected_content(resource_name: str) -> List[Dict]:
        """
        Read expected content for a specific resource

        Args:
            resource_name: Name of resource (e.g., 'posts', 'comments')

        Returns:
            List of expected items
        """
        file_path = f"test_data/expected_{resource_name}.json"
        return FileHelper.read_json(file_path)

    @staticmethod
    def write_json(file_path: str, data: Any) -> None:
        """
        Write data to JSON file

        Args:
            file_path: Relative path to JSON file from project root
            data: Data to write
        """
        root = FileHelper.get_project_root()
        full_path = root / file_path

        # Create directory if it doesn't exist
        full_path.parent.mkdir(parents=True, exist_ok=True)

        with open(full_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)