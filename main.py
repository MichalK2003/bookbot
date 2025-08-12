from stats import get_word_count
from stats import get_character_count

def get_book_text(path):
    f = open(path)
    
    return f.read()

def main():
    book_text = get_book_text("books/frankenstein.txt")
    word_count_result = get_word_count(book_text)

    print(f"{word_count_result} words found in the document")
    print(get_character_count(book_text))
    
main()