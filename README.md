# bookbot

BookBot is my first [Boot.dev](https://www.boot.dev) project!
This is a python program that takes the filepath of a .txt file as an argument, and prints a report containing the total word count and a breakdown of how many times each alphabetical character appears in the text, ordered from most to least used. It requires python3 to be installed.

To use it, navigate to the main bookbot directory in your console, and type:
python3 main.py <path_to_book>

Replace <path_to_book> with the path to the desired book file. Some example public domain books are provided, courtesty of Project Gutenberg (www.gutenberg.org.), in the books directory. For example, to recieve a report on the classic Anglo-Saxon epic poem Beowulf, you would type:
python3 main.py books/beowulf.txt