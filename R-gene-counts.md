How many reads were assigned to GeneA in the first treated sample?

To answer that in R, we first create a small table called a data frame.
Try running this code in the R console:

```
counts <- data.frame(
  control_1 = c(10, 25),
  control_2 = c(12, 24),
  treated_1 = c(40, 26),
  treated_2 = c(38, 25),
  row.names = c("GeneA", "GeneB")
)
counts
```

Typing 'counts' at the end displays the table. Each 'c()' groups two counts for one sample.

Here is an example:

treated_1 = c(40, 26) gives GeneA 40 reads and GeneB 26 reads. The row names tell R what gene comes first.

If you wanted to look up one count, try running this:

```
counts["GeneA", "treated_1"]
```
R will print '[1] 40'. Inside the brackets, the name before the comma would select the row (which is the gene in this example), and the name after it selects the column (the sample).

How would you look up GeneB in the second control sample?
Write the command yourself, then check whether R returns 24. 
