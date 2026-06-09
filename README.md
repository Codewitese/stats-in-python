# Assignment 2

A minimal Python 3 utility for computing descriptive statistics from a tab-delimited text file.
You select a 0-based column index on the command line; the script reads that column, stores valid numeric values in a list, and prints a formatted summary.

# Features

- Parses tab-delimited text files (no external libraries).

- 0-based column selection from the command line.

- Stores values in a Python list (transparent, auditable).

- Ignores empty cells and the string "NaN" (case-insensitive).

- Graceful handling of non-numeric values (reported and skipped).

- Handles out-of-range column indices and missing files.

- Outputs statistics with consistent spacing and 3 decimal places.

# Requirements

-Python 

- Data files must be tab-delimited (\t). (The script assumes 6 columns, but will work with any number provided the index exists.)

# Installation

-No installation needed. Place stats_in_python.py in your working directory alongside your data files.

# Usage
- python3 stats_in_python.py <input_file> <column_index>


- <input_file>: path to a tab-delimited text file (e.g., data_file.txt)

- <column_index>: 0-based integer (e.g., 3 selects the 4th column)

# Examples
Compute stats for the 4th column in data_file.txt
python3 stats_in_python.py data_file.txt 3

# Use a different file and the 1st column
python3 stats_in_python.py data_file3.txt 0

# Use an absolute or relative path
python3 stats_in_python.py ./data/data_file2.txt 4

# Input Format

- Delimiter: TAB (\t)

- Cells: numeric or text

= Missing/ignored values: empty strings ("") and "NaN" (any case) are ignored

# Example (.txt) row (6 columns):

- 42	3.14	NaN	8.0	hello	97

# Output Format (example)
    Column: 3

        Count     =   125.000
        ValidNum  =   125.000
        Average   =    57.440
        Maximum   =    97.000
        Minimum   =    16.000
        Variance  =   308.490
        Std Dev   =    17.564
        Median    =    58.000

# Field definitions

- Count — number of rows where the selected column exists (before filtering).

- ValidNum — number of values successfully parsed as floats (after filtering).

- Average — arithmetic mean of valid values.

- Maximum / Minimum — extrema over valid values.

- Variance / Std Dev — sample variance (÷ n-1) and its square root when ValidNum ≥ 2; otherwise both reported as 0.000.

- Median — middle value of the sorted valid list (or average of the two middles if even count).

- Error & Skip Messages

- The script emits clear, single-line diagnostics:

- Non-numeric cell (line is processed but value skipped):

- Skipping line number 18 : could not convert string to float: 'a'


- Column index out of range for a line (execution stops immediately):

- Exiting: There is no valid 'list index' in column 10 in line 1 in file: data_file3.txt


- No valid numeric values were found in the selected column (execution stops):

- Error: There were no valid number(s) in column 3 in file: data_file3.txt

# Design Notes

- No external dependencies: Only sys and math are used to keep the script portable.

- Transparency: All retained values live in a single list (numbers) for easy inspection.

- Robust parsing: Empty, "NaN", and non-numeric values are handled predictably.

# Quick Verification

- Ensure your data is tab-delimited (TSV). If you opened the file in a spreadsheet editor, re-export as Tab Separated.

- Remember the column index is 0-based (3 → 4th column).

- If spacing looks off in a rich terminal, copy the text into a plain-text editor with a monospaced font.



