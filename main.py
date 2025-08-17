import sys
from stats import get_word_count
from stats import sort_dictionaty

def get_book_text(path):
    f = open(path)
    
    return f.read()

def main():
    book_path = sys.argv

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
        
    print_report(book_path)
    
main()