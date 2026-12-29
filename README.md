# Python Data Cleaning and Report Tool

## Project description
This project reads student data from a CSV file, cleans common data problems, removes duplicate records, and creates a summary report.

## Requirements
- Python 3
- No extra Python packages are required.

## Files
- `main.py` — program source code
- `data.csv` — sample input data
- `cleaned_data.csv` — generated cleaned output
- `report.txt` — generated summary report

## How to run
1. Keep `main.py` and `data.csv` in the same folder.
2. Open a terminal in that folder.
3. Run: `python main.py`
4. Open `cleaned_data.csv` and `report.txt` to see the results.

## Cleaning performed
- Removes extra spaces from text.
- Treats common missing-value words as blank.
- Converts Age and Marks to numbers.
- Marks Age outside 0–120 and Marks outside 0–100 as blank.
- Removes exact duplicate records after cleaning.

## Report includes
- Original and cleaned row counts
- Duplicate and invalid-value counts
- Average age and marks
- Highest and lowest marks
- Number of records in each city

## Input format
The CSV file must contain these columns: `Name`, `Age`, `Marks`, `City`.
