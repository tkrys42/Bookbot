def num_words(text):
    words = text.split()
    count = len(words)
    return count

def num_char(text):
    char_count = {}
    text = text.lower()
    for char in text:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def sort_on(char_dict):
    return char_dict["num"]

def chars_to_sorted_list(characters):
    #take the char and num keys and values from character-count dictionary established in main.py (characters)
    #build a list of dicts and append key and value pairs char and num into new dictionaries in it
    list_of_dicts = []
    for char, num in characters.items():
        list_of_dicts.append({"char": char, "num": num})
    # sort the list based on the values of "num" keys (sort_on function)
    list_of_dicts.sort(key=sort_on, reverse=True)
    return list_of_dicts