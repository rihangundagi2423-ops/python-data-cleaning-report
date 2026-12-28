"""
Python Mini Project: Data Cleaning and Report Tool
Run: python main.py
Input: data.csv (included sample file)
Output: cleaned_data.csv and report.txt
"""

import csv
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data.csv"
CLEANED_FILE = BASE_DIR / "cleaned_data.csv"
REPORT_FILE = BASE_DIR / "report.txt"


def clean_text(value):
    """Trim extra spaces and convert empty-like values to blank."""
    if value is None:
        return ""
    value = re.sub(r"\s+", " ", str(value)).strip()
    if value.lower() in {"", "na", "n/a", "null", "none", "nan"}:
        return ""
    return value


def clean_number(value):
    """Return a valid number or None."""
    value = clean_text(value)
    if not value:
        return None
    value = value.replace(",", "")
    try:
        number = float(value)
        if number.is_integer():
            return int(number)
        return number
    except ValueError:
        return None


def load_rows(path):
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("The CSV file is empty or has no header row.")
        return list(reader), reader.fieldnames


def clean_records(rows):
    cleaned = []
    seen = set()
    removed_duplicates = 0
    invalid_age = 0
    invalid_marks = 0

    for row in rows:
        name = clean_text(row.get("Name", ""))
        age = clean_number(row.get("Age", ""))
        marks = clean_number(row.get("Marks", ""))
        city = clean_text(row.get("City", ""))

        if age is not None and (age < 0 or age > 120):
            age = None
        if marks is not None and (marks < 0 or marks > 100):
            marks = None

        if clean_text(row.get("Age", "")) and age is None:
            invalid_age += 1
        if clean_text(row.get("Marks", "")) and marks is None:
            invalid_marks += 1

        record = {"Name": name, "Age": age if age is not None else "",
                  "Marks": marks if marks is not None else "", "City": city}

        key = tuple(str(record[field]).casefold() for field in record)
        if key in seen:
            removed_duplicates += 1
            continue
        seen.add(key)
        cleaned.append(record)

    return cleaned, removed_duplicates, invalid_age, invalid_marks


def save_cleaned(rows):
    fieldnames = ["Name", "Age", "Marks", "City"]
    with CLEANED_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def make_report(original_count, cleaned, duplicates, invalid_age, invalid_marks):
    valid_marks = [float(row["Marks"]) for row in cleaned if row["Marks"] != ""]
    valid_ages = [float(row["Age"]) for row in cleaned if row["Age"] != ""]
    city_counts = Counter(row["City"] for row in cleaned if row["City"])

    lines = [
        "PYTHON DATA CLEANING AND REPORT",
        "=" * 36,
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        f"Original rows: {original_count}",
        f"Rows after cleaning: {len(cleaned)}",
        f"Duplicate rows removed: {duplicates}",
        f"Invalid age values changed to blank: {invalid_age}",
        f"Invalid marks values changed to blank: {invalid_marks}",
        f"Missing/blank names: {sum(1 for row in cleaned if not row['Name'])}",
        "",
        "SUMMARY",
        "-------",
        f"Valid age count: {len(valid_ages)}",
        f"Average age: {sum(valid_ages) / len(valid_ages):.2f}" if valid_ages else "Average age: Not available",
        f"Valid marks count: {len(valid_marks)}",
        f"Average marks: {sum(valid_marks) / len(valid_marks):.2f}" if valid_marks else "Average marks: Not available",
        f"Highest marks: {max(valid_marks):g}" if valid_marks else "Highest marks: Not available",
        f"Lowest marks: {min(valid_marks):g}" if valid_marks else "Lowest marks: Not available",
        "",
        "RECORDS BY CITY",
        "---------------",
    ]
    if city_counts:
        lines.extend(f"{city}: {count}" for city, count in sorted(city_counts.items()))
    else:
        lines.append("No city information available.")
    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    if not INPUT_FILE.exists():
        print("Error: data.csv was not found. Keep it in the same folder as main.py.")
        return

    try:
        rows, headers = load_rows(INPUT_FILE)
        required = {"Name", "Age", "Marks", "City"}
        if not required.issubset(set(headers)):
            missing = ", ".join(sorted(required - set(headers)))
            print(f"Error: data.csv is missing these columns: {missing}")
            print("Required columns: Name, Age, Marks, City")
            return

        cleaned, duplicates, invalid_age, invalid_marks = clean_records(rows)
        save_cleaned(cleaned)
        make_report(len(rows), cleaned, duplicates, invalid_age, invalid_marks)

        print("Project completed successfully!")
        print(f"Input rows: {len(rows)}")
        print(f"Cleaned rows: {len(cleaned)}")
        print(f"Duplicate rows removed: {duplicates}")
        print(f"Created: {CLEANED_FILE.name}")
        print(f"Created: {REPORT_FILE.name}")
    except (OSError, csv.Error, ValueError) as error:
        print(f"Could not process the file: {error}")


if __name__ == "__main__":
    main()
