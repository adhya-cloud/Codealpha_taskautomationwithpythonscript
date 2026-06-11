# Task Automation With Python Scripts

## Introduction

Task Automation With Python Scripts is a simple and practical Python project created for the CodeAlpha internship task. The project focuses on automating small, real-life repetitive work so that users can save time and avoid doing the same manual steps again and again.

This toolkit runs from the terminal and gives a clean menu where the user can choose an automation task. It is beginner-friendly, easy to test, and uses important Python concepts such as file handling, regular expressions, folder operations, and web requests.

## Task Goal

Automate a small, real-life repetitive task using Python scripts.

## What This Project Does

- Moves all `.jpg` and `.jpeg` files from one folder to another.
- Extracts all email addresses from a `.txt` file and saves them into another file.
- Scrapes the title of a webpage and saves it in a text file.

## Live Demo Screenshot

![Live demo screenshot](assets/live-demo-screenshot.svg)

## Key Concepts Used

- `os` for folder creation and path-related automation.
- `shutil` for moving files between folders.
- `re` for extracting email addresses with regular expressions.
- `requests` for fetching webpage HTML.
- File handling for reading input files and writing output files.
- Error handling for safer terminal usage.

## Project Structure

```text
Codealpha_taskautomationwithpythonscript/
├── assets/
│   └── live-demo-screenshot.svg
├── input/
│   └── sample_contacts.txt
├── output/
│   └── .gitkeep
├── README.md
├── requirements.txt
└── task_automation_toolkit.py
```

## How To Run

1. Clone this repository:

```bash
git clone https://github.com/adhya-cloud/Codealpha_taskautomationwithpythonscript.git
```

2. Open the project folder:

```bash
cd Codealpha_taskautomationwithpythonscript
```

3. Install requirements:

```bash
python -m pip install -r requirements.txt
```

4. Run the script:

```bash
python task_automation_toolkit.py
```

## Sample Test

Choose option `2` from the menu and press Enter for both default paths. The program reads:

```text
input/sample_contacts.txt
```

and saves extracted emails to:

```text
output/extracted_emails.txt
```

## Sample Output

```text
Done. 3 unique email address(es) saved to: output/extracted_emails.txt
```

## Author

Created by Adhya for CodeAlpha Task 3: Task Automation with Python Scripts.
