Welcome to a simple yet elegant guide to utilizing Python3 for bioinformatics workflows

To start, have a code editor (preferably VSCODE or PyCharm) up and running. 

If you need a tutorial, follow official guide: 

VScode(Recommended):https://code.visualstudio.com/docs/introvideos/basics

PyCharm: https://www.jetbrains.com/help/pycharm/quick-start-guide.html



Once you have the code editor set up, do the following:

Check python version in powershell:

* py --version

if no version number is outputted, try this link: https://www.python.org/downloads/

Let's get to the setting up the folder for project:

Create a new folder, title it "bio-world" and open it with File > Open Folder.

Inside that folder, create a file names "hello.py", and add this line:

print("Ready to start!")

Then, in Vscode, open View > Command Palette and run Python: Select Interpreter. Choose the python 3 installation. The interpreter is the program that VS Code runs to run our python code.

Choose Terminal > New Terminal, and run "python hello.py"... The output should be "Ready to Start!".

What you can do now is save each .py file with the name given and it's content and then save it. 

Open the terminal in the folder you've created, and run python sample_count.py, that script asks for input.

Then, run python column_average.py read_measurements.tsv: You are running a script called "column_average.py" and it passess it a file name called "read_measurements.tsv"

Ensure that all indentations are properly sorted withing python code: That can be lines idented under if, for, while, def.

Check the input with if and while:

The example show counts labels needed for a batch with two tubes per sample. input() gives you text. int() converts it to a whole number, and try and except allow you to handle invalid input gracefully.

you can save this as sample_count.py:
```
while True:
    try:
        sample_count  = int(input("How many samples in the batch?\n"))
    except ValueError:
        print("Please enter a whole number!")
        continue
    if sample_count > 0:
        break
    print("Enter a count greater than 0!")
tubes_in_sample = 2
tubes_to_label = sample_count * tubes_in_sample
print(f"tubes to label = {tubes_to_label}")
```
Run python sample_count.py and enter 4. The script prints tubes to label = 8. If you try 2.5 and 0 before entering 4, you can see how the loop handles the invalid input format and out of range count. continue goes back to the prompt, break leaves loop when count is valid.

Count DNA bases with for and a function:

Use a for loop to visit each item in a string or list. The function below shows one gc_count for each G or C in an uppercase DNA sequence. return gives that count back to the code that called the function.

You can save it as gc_count.py:
```
def count_gc(sequence):
    gc_count = 0
    for base in sequence:
        if base == "G" or base == "C":
            gc_count = gc_count + 1
    return gc_count

dna = "ATGCCGTA"

gc_count = count_gc(dna)
sequence_length = len(dna)

print(f"total gc count : {gc_count}")
if  sequence_length > 0:
    gc_percent = (gc_count / sequence_length) * 100
    print(f"GC % {gc_percent:.1f}%")
else:
    print("GC content not identified")
```
After running python gc_count.py, the outpout shows four G or C bases out of the eight total bases, 50.0% GC. If you change the dna by hand before running the script again to something like 'AGCT", the .1f f-string format will show one demical place.

A tab seperated file uses a tab betweeen adjacent fields. Here is an example that has three columns and no header:

Index:              Field:

0                  Read ID

1                  Read Length in bases

2                  Number of mismatches

Save this as separate read_measurements.tsv file with five rows with tabs between fields. 
```
read_01 75  0
read_01 100  2
read_01 NaN  0
read_01 missing  1
read_01 125  3
```
Then with 'open()' closes the file when the block ends. Loop over its lines and use 'split("\t") to reach the target field. 'float()' converts numbers and decimals. It raises ValueError for text like missing, and 'math.isfinite()' filters values like NaN. It also ensures that a 0.0 value is a valid format.

Save this a column_average.py:

```
import sys
import math

if len(sys.argv) != 2:
    sys.exit("Run python column_average.py read_measurem,ents.tsv")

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
```
parse_column = 1 averages three valid length to 100.00, and parse_column = 2 averages all five mismatch counts, which includes both zeros to 1.20.