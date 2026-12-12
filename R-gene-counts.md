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
Which gene shows the larger difference between the two groups? 

Earlier, you looked up one count at a time.

Now you will use 'rowMeans()' to calculate an average for each gene.

### Run the code that creates 'counts' earlier in this lesson, and then run:

```
control_mean <- rowMeans(counts[, c("control_1", "control_2")])
treated_mean <- rowMeans(counts[, c("treated_1", "treated_2")])

data.frame(control_mean, treated_mean)
```
The blank space before the comma in 'counts[,...]' tells R to keep every Row.

The names after the comma select the two sample columns to average.

For GeneA, the control mean is '(10 + 12) / 2', which results in 11.

### Your outcome should look similar to this:

| Gene | Control mean | Treated mean |
|------|-------------:|-------------:|
| GeneA|     11.0     |      39.0    |
| GeneB|     24.5     |      25.5    |

Give it a try, subtract the control mean from the treated mean for each gene.

Which gene has the larger increase?

### [ANSWER] - GeneA increases by 28 reads on average ('39-11').
GeneB increases by 1 read on average ('25.5-24.5 = 1').

The averages summarize raw counts.

A differential expression analysis accounts for sequencing depth and variation between samples when testing whether expression differs between groups.
