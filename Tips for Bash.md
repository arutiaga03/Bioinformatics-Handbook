The best way to get a better understanding is to try it out in the terminal.
Just experiment with using it and applying it.

I'll break up this tips section for Basic commands, Wildcards, and Parsing.

For any of those commands you can use 
```
man ls
```
This will open manual for ls, press q to exit

## Wildcards: List files that match a pattern

Start in your home directory and run these commands one step at a time:

```
cd
```
(1) Navigates you to home directory
```
mkdir wildcard_exercise
```
(2) Makes a new directory. Creates new folder named 'wildcard_exercise'
```
cd wildcard_exercise
```
(3) Navigates you to the new folder you've created

```
touch sample_a.txt sample_b.txt control_a.txt
```
(4) Creates three empty files at once. If a file already exists, 'touch' will just update its timestamps without changing the content.
then run:
```
ls
```
to see all three files.
Now predict which files this command will list:

```
ls sample_*.txt
```
You should see sample_a.txt and sample_b.txt. The '*' matches zero or more characters. 

Both file names start with sample_ and end in .txt, so they match the pattern. The file 'control_a.txt' has a different beginning.

Try it here, what do you expect this command to show?
```
ls *.txt
```
