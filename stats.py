def get_word_count(book_text):
    words = book_text.split()
    return len(words)


def get_character_count(text):
    dictionary = {}
    text = text.lower()
    
    for char in text:
        if char in dictionary:
            dictionary[char] += 1
        else:
            dictionary[char] = 1
        
    return dictionary


def sort_dictionaty(book):
    char_dict = get_character_count(book)
    char_list = [
        {"char": char, "num": count}
        for char, count in char_dict.items()
        if char.isalnum()
    ]
    
    char_list.sort(key=lambda x: x["num"], reverse=True)
    
    return char_list