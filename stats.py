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