import sys
from stats import get_word_count
from stats import sort_dictionaty

def get_book_text(path):
    f = open(path)
    
    return f.read()

def main():
    def print_report(path):
        book = get_book_text(path)
        letter_list = sort_dictionaty(book)
    
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path}")
        print("----------- Word Count ----------")
        print(f"Found {get_word_count(book)} total words")
        print("--------- Character Count -------")
        for item in letter_list:
            print(f"{item['char']}: {item['num']}")
        print("============= END ===============")
    
    book_path = sys.argv
        
    if len(book_path) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    book_path = sys.argv[1]
    
    print_report(book_path)
    
main()