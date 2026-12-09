# Tips for Python

Here are some tips for python below that can help ease your experience using it. It is recommended to use Pycharm as it is very user friendly and can help you find what codes you need to use. 

## Tips

print()	 = Displays information

len() =	Counts items

type()	= Identifies an object's data type

range()	= Generates a sequence of numbers

str()	= Converts something to a string

int()	= Converts something to an integer

float()	= Converts something to a decimal

open()	= Opens a file

## Examples putting some code to use 

### Create a list of gene names
genes = ["Gene1, Gene2, Gene3"]

### Count the number of genes
print(len(genes))

### Display each gene
for gene in genes:
    print(gene)

### Filter items with a condition

for genes in gene:
    if gene != "Gene2":
        print(gene)

## How to read a TSVfile

### Check your working directory

import os

print(os.getcwd())

### Open a TSV file and read it line by line
with open("read_measurements.tsv", "r") as file:
    for line in file:
        print(line.strip())

## How to run the scripts

There are 2 different ways to run a script for python. One involves Pycharm and the other is in our own terminal. We will show you how to run a script on both systems. 

### Running a script on Pycharm

Click the green "Run" button next to your script, and make sure the active Python interpreter at the bottom right matches the environment where your packages are installed.

### Running a script on your Terminal 

You must first find your scripts folder and run:

python3 script_name.py
