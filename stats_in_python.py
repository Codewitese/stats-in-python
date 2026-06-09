

import sys
import math

# Parse args (file path and 0-based column index)
if len(sys.argv) != 3:
    print("Usage: python3 stats_in_python.py <input_file> <column_index>")
    sys.exit(1)

in_file = sys.argv[1]
try:
    column_to_parse = int(sys.argv[2])
    if column_to_parse < 0:
        raise ValueError
except ValueError:
    print("Error: <column_index> must be a non-negative integer (0-based).")
    sys.exit(1)

# Prepare storage (list for valid floats, and count of rows where column exists)
numbers = []                  # store ONLY valid numeric floats from chosen column
total_rows_in_column = 0      # rows where that column exists (before filtering)

# ---- read file ----
try:
    with open(in_file, "r", encoding="utf-8") as infile:
        lineno = 0
        for raw_line in infile:
            lineno += 1
            line = raw_line.rstrip("\n")
            if not line:
                continue

            parts = line.split("\t")  # tab-delimited

            # out-of-bounds column
            try:
                value = parts[column_to_parse].strip()
                total_rows_in_column += 1
            except IndexError:
                print()
                print(f"Exiting: There is no valid 'list index' in column {column_to_parse} in line {lineno} in file: {in_file}")
                sys.exit(1)

            # silently ignore empty / NaN values
            if value == "" or value.lower() == "nan":
                continue

            # non-numeric -> print "Skipping line number ..." and continue
            try:
                numbers.append(float(value))
            except ValueError as e:
                # e is like: could not convert string to float: 'w'
                print(f"Skipping line number {lineno} : {e}")
                continue

except FileNotFoundError:
    print(f"Error: File not found -> {in_file}")
    sys.exit(1)
except OSError as e:
    print(f"Error opening file: {e}")
    sys.exit(1)

# ---- no valid numbers ->
if len(numbers) == 0:
    print()
    print(f"Error: There were no valid number(s) in column {column_to_parse} in file: {in_file}")
    sys.exit(0)

# ---- compute stats----
n = len(numbers)
x_min = min(numbers)
x_max = max(numbers)
x_sum = sum(numbers)
x_avg = x_sum / n

if n >= 2:
    sq_sum = 0.0
    for x in numbers:
        d = x - x_avg
        sq_sum += d * d
    variance = sq_sum / (n - 1)           # variance
    std_dev = math.sqrt(variance)
else:
    variance = 0.0
    std_dev = 0.0

# median
sorted_nums = sorted(numbers)
mid = n // 2
if n % 2 == 1:
    med = sorted_nums[mid]
else:
    med = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0

# Print with exact spacing: 4 spaces before Column:, one blank line, then 8 spaces before each stat
# 4 spaces before Column:
print(f"    Column: {column_to_parse}")
print()  # exactly one blank line between Column and stats

# 8 spaces before each label; all numeric values with 3 decimals
print(f"        {'Count':<10} = {float(total_rows_in_column):10.3f}")
print(f"        {'ValidNum':<10} = {float(n):10.3f}")
print(f"        {'Average':<10} = {x_avg:10.3f}")
print(f"        {'Maximum':<10} = {x_max:10.3f}")
print(f"        {'Minimum':<10} = {x_min:10.3f}")
print(f"        {'Variance':<10} = {variance:10.3f}")
print(f"        {'Std Dev':<10} = {std_dev:10.3f}")
print(f"        {'Median':<10} = {med:10.3f}")
