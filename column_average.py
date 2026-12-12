import math
import sys

if len(sys.argv) != 2:
    sys.exit("Run python column_average.py read_measurements.tsv")

data_file = sys.argv[1]
parse_column = 1
numbers = []
row_count = 0

try:
    with open(data_file, "r") as infile:
        for line in infile:
            row_count = row_count + 1
            fields = line.split()
            try:
                value_text = fields[parse_column]
            except IndexError:
                sys.exit(f" column {parse_column} is missing in row {row_count}")


            try:
                value = float(value_text)
            except ValueError:
                continue

            if math.isfinite(value):
                numbers.append(value)

except OSError:
    sys.exit(f"can't read {data_file}.")

valid_count = len(numbers)
print(f"Rows read : {row_count}")
print(f"Entries: {valid_count}")
if valid_count > 0:
    average = sum(numbers) / valid_count
    print(f"average: {average:.2f}")
else:
    print("average: N/A ")