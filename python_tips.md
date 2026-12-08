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

## How to read a TSfile

### Open a TSV file
with open("read_measurements.tsv", "r") as file:
    for line in file:
        print(line.strip())
