#!/usr/bin/env python3
"""
Task Automation Toolkit

A menu-based Python project that automates three small, real-life repetitive
tasks: moving JPG files, extracting emails from text, and saving a webpage
title.
"""

from __future__ import annotations

import os
import re
import shutil
from datetime import datetime
from pathlib import Path
from typing import Iterable

try:
    import requests
except ImportError:
    requests = None


BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")


def ensure_folders() -> None:
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def print_header(title: str) -> None:
    print("\n" + "=" * 64)
    print(title.center(64))
    print("=" * 64)


def ask_path(message: str, default: Path | None = None) -> Path:
    suffix = f" [{default}]" if default else ""
    value = input(f"{message}{suffix}: ").strip().strip('"')
    return Path(value) if value else Path(default) if default else Path()


def move_jpg_files(source: Path, destination: Path) -> int:
    source = source.expanduser().resolve()
    destination = destination.expanduser().resolve()

    if not source.exists() or not source.is_dir():
        raise FileNotFoundError(f"Source folder not found: {source}")

    destination.mkdir(parents=True, exist_ok=True)
    moved = 0

    for file_path in source.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in {".jpg", ".jpeg"}:
            target = destination / file_path.name
            if target.exists():
                target = destination / f"{file_path.stem}_{timestamp()}{file_path.suffix}"
            shutil.move(str(file_path), str(target))
            moved += 1

    return moved


def unique_sorted(items: Iterable[str]) -> list[str]:
    return sorted(set(items), key=str.lower)


def extract_emails(input_file: Path, output_file: Path) -> int:
    input_file = input_file.expanduser().resolve()
    output_file = output_file.expanduser().resolve()

    if not input_file.exists() or not input_file.is_file():
        raise FileNotFoundError(f"Input text file not found: {input_file}")

    text = input_file.read_text(encoding="utf-8", errors="ignore")
    emails = unique_sorted(EMAIL_PATTERN.findall(text))

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text("\n".join(emails) + ("\n" if emails else ""), encoding="utf-8")
    return len(emails)


def scrape_webpage_title(url: str, output_file: Path) -> str:
    if requests is None:
        raise RuntimeError("The 'requests' package is missing. Run: pip install -r requirements.txt")

    response = requests.get(url, timeout=15, headers={"User-Agent": "PythonAutomationToolkit/1.0"})
    response.raise_for_status()

    match = re.search(r"<title[^>]*>(.*?)</title>", response.text, flags=re.IGNORECASE | re.DOTALL)
    title = re.sub(r"\s+", " ", match.group(1)).strip() if match else "No title found"

    output_file = output_file.expanduser().resolve()
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(f"URL: {url}\nTitle: {title}\nSaved: {datetime.now()}\n", encoding="utf-8")
    return title


def run_move_jpg() -> None:
    print_header("Move JPG Files")
    source = ask_path("Enter source folder", INPUT_DIR)
    destination = ask_path("Enter destination folder", OUTPUT_DIR / "jpg_files")
    count = move_jpg_files(source, destination)
    print(f"Done. {count} JPG/JPEG file(s) moved to: {destination}")


def run_extract_emails() -> None:
    print_header("Extract Email Addresses")
    input_file = ask_path("Enter .txt file path", INPUT_DIR / "sample_contacts.txt")
    output_file = ask_path("Enter output file path", OUTPUT_DIR / "extracted_emails.txt")
    count = extract_emails(input_file, output_file)
    print(f"Done. {count} unique email address(es) saved to: {output_file}")


def run_scrape_title() -> None:
    print_header("Scrape Webpage Title")
    url = input("Enter webpage URL [https://example.com]: ").strip() or "https://example.com"
    output_file = ask_path("Enter output file path", OUTPUT_DIR / "webpage_title.txt")
    title = scrape_webpage_title(url, output_file)
    print(f"Done. Title saved: {title}")


def main() -> None:
    ensure_folders()

    while True:
        print_header("Task Automation Toolkit")
        print("1. Move all .jpg/.jpeg files from a folder")
        print("2. Extract all email addresses from a .txt file")
        print("3. Scrape the title of a webpage")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ").strip()
        if choice == "4":
            print("Goodbye!")
            break

        try:
            if choice == "1":
                run_move_jpg()
            elif choice == "2":
                run_extract_emails()
            elif choice == "3":
                run_scrape_title()
            else:
                print("Invalid choice. Please select 1, 2, 3, or 4.")
        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
