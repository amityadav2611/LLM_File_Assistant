import os
import datetime
from typing import List, Dict, Optional
from utils.parser import extract_text_from_file
from utils.logger import get_logger

logger = get_logger(__name__)


def read_file(filepath: str) -> Dict:
    """
    Read a file (PDF, TXT, DOCX) and return structured response.
    """
    try:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")

        text = extract_text_from_file(filepath)

        stats = os.stat(filepath)

        return {
            "success": True,
            "content": text,
            "metadata": {
                "filepath": filepath,
                "size": stats.st_size,
                "modified": datetime.datetime.fromtimestamp(stats.st_mtime).isoformat()
            }
        }

    except Exception as e:
        logger.error(f"Error reading file: {e}")
        return {
            "success": False,
            "error": str(e)
        }


def list_files(directory: str, extension: Optional[str] = None) -> List[Dict]:
    """
    List files in directory with optional extension filtering.
    """
    try:
        if not os.path.isdir(directory):
            raise NotADirectoryError(f"Invalid directory: {directory}")

        files_data = []

        for root, _, files in os.walk(directory):
            for file in files:
                if extension and not file.lower().endswith(extension.lower()):
                    continue

                full_path = os.path.join(root, file)
                stats = os.stat(full_path)

                files_data.append({
                    "name": file,
                    "path": full_path,
                    "size": stats.st_size,
                    "modified": datetime.datetime.fromtimestamp(stats.st_mtime).isoformat()
                })

        return files_data

    except Exception as e:
        logger.error(f"Error listing files: {e}")
        return []


def write_file(filepath: str, content: str) -> Dict:
    """
    Write content to a file.
    """
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "success": True,
            "message": f"File written successfully: {filepath}"
        }

    except Exception as e:
        logger.error(f"Error writing file: {e}")
        return {
            "success": False,
            "error": str(e)
        }


def search_in_file(filepath: str, keyword: str) -> Dict:
    """
    Search keyword in file with context.
    """
    try:
        result = read_file(filepath)
        if not result["success"]:
            return result

        text = result["content"]
        keyword_lower = keyword.lower()

        matches = []
        lines = text.split("\n")

        for i, line in enumerate(lines):
            if keyword_lower in line.lower():
                context = "\n".join(lines[max(0, i-1): i+2])
                matches.append(context)

        return {
            "success": True,
            "keyword": keyword,
            "matches": matches,
            "total_matches": len(matches)
        }

    except Exception as e:
        logger.error(f"Error searching file: {e}")
        return {
            "success": False,
            "error": str(e)
        }