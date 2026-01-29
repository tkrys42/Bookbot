import sys
from stats import num_words
from stats import num_char
from stats import sort_on
from stats import chars_to_sorted_list

def get_book_text(filepath):
    with open (filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    text = get_book_text(sys.argv[1])
    word_count = num_words(text)
    characters = num_char(text)
    sorted_chars = chars_to_sorted_list(characters)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for entry in sorted_chars:
        char = entry["char"]
        num = entry["num"]
        # If the character is not an alphabetical character, skip it
        if not char.isalpha():
            continue
        print(f"{char}: {num}")
    print("============= END ===============")



main()