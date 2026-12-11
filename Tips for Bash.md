# Tips for Bash!

The best way to get a better understanding is to try it out in the terminal.
Just experiment with using it and applying it.

I'll break up this tips section for Basic commands, Wildcards, and Parsing.

For any of those commands you can use man \<command>. This will provide detailed information about that command. It will also provide potential shortcuts when using the command.

## Make sure you update your packages:

sudo apt update =  Windows  

brew install update = macOS

sudo Windows and brew for macOS

Depending on what you're doing you may need to install certain "Packages". 

sudo apt install -y curl jq unzip tree = Installs "curl" "jq" "unzip" and "tree" (-y means yes to allow install)

echo "All tools installed successfully!" = When it has completed you can have it tell you it finished.

## Screens:

If you are doing a project that requires long running commands, screens provide a way to continue within another shell without needing to be on the internet. You can have multiple open and running at the same time. 

screen -S session_name = Start a named screen

screen -ls = List all running sessions

screen -r session_name = Reattach to a session

screen -X -S session_name quit = Kill detached session

Ctrl + a then d = Detach from screen

exit = leave screen


## Basic commands:

press q to exit

### Examples:

man ls

cd projects

cp file.txt copy.txt

rm file.txt

echo "hello"

mv file.txt newfile.txt


#1. Check your current location:
pwd

#2. Create a directory:
mkdir bash_practice

#3. Enter the directory:
cd bash_practice

#4. Create a file:
touch notes.txt

#5. Add text to the file:
echo "Learning Bash commands" > notes.txt

#6. Display the contents:
cat notes.txt

#7. Make a copy:
cp notes.txt backup.txt

#8. Rename the backup:
mv backup.txt notes_backup.txt

#9. List the files:
ls -l

## Nano

Nano is a command line text editor that runs inside Bash where you can create and edit files. This is where you can write scripts and have it run in the main terminal. You MUST add shebang at the top of the nano file if you plan on executing the file. Shebang is \#!/bin/bash.

nano file.txt name = create a nano file (.sh .py .whatever)

## Wildcards: 

\*.txt = Matches zero or more characters (\*)

file?.txt = Matches exactly one character (?)

file[abc].txt = Matches any one character inside brackets ([abc])

[a-z]*.txt = Matches any one lowercase letter from a to z ([a-z])

[A-Z]*.txt = Matches any one uppercase letter from a to z ([A-Z])

file[0-9].txt = Matches any one digit from 0 to 9 ([0-9])

file[!abc].txt = Matches any one character except a, b, or c ([!abc])



Combinations:



ls *.txt =	Lists all .txt files

cp *.txt =  backup/	Copies all .txt files into backup

rm *.tmp =	Removes all .tmp files

mv file?.txt backup/	= Moves matching files

cat chapter*.txt =	Displays matching chapter files

touch file[1-5].txt	= Creates five numbered files


### Example:

apple.txt
banana.txt
apricot.txt
file1.txt
file2.txt
file10.txt
notes.csv
.hidden.txt

ls *.txt

ls a*

ls file?.txt


## Pipelining: 

\| = takes standard output from on command and uses it has the standard input for another

\>	= Output redirection	Sends output into a file, overwriting existing content

\>> = Append redirection	Sends output into a file, adding to existing content

\<	= Input redirection	Takes input from a file instead of the keyboard


cat file.txt | sort = sorts content in file.txt

cat file.txt | grep "PFAS" = displays lines from file.txt that contain "PFAS"

ls > files.txt = runs ls uses the output and saves into files.txt

sort < names.txt = takes content from names.txt and sorts them


## Parsing: 

 -d: Specifies the delimiter
  
 -f: Specifies which fields to extract
 
 -c: Extracts specific character positions

head file.txt = displays first 10 lines (default)

head -n 5 file.txt = displays first 5 lines

tail file.txt = displays last 10 lines (defult)

tail -n 5 file.txt = displays last 5 lines

cut -d ',' -f 1 file.csv = takes out from the first coloumn from comma seperated file

sort names.txt = sorts alphabetcally

sort -r names.txt = sorts names reverse order

wc -l =	Counts lines

wc -w	= Counts words

wc -c	= Counts bytes

wc -m	= Counts characters

### Try this command in bash

```
printf '%s\n' sample_a sample_a sample_b sample_a sample_c sample_b | sort |uniq -c


```
'printf' prints one label per line
'|' passes output of one command to the next
'sort' matches labels next to each other
'uniq -c' counts each group.


The following counts should be present:
```
3 sample_a
2 sample_b
1 sample_c
```
Try it for yourself!

Remove '| sort' and run the command again.

Why does 'sample_a' appear on several output lines?

'uniq' groups only neighboring lines, so repeated labels have to be together for it to count as one group

### Examples:

Alex

Sam

Jordan

20

22

21

paste names.txt ages.txt = 

Alex    20

Sam     22

Jordan  21


