
from stats import *
import sys

def print_report(book, words, freq):
    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {book}...')
    print('----------- Word Count ----------')
    print(f'Found {words} total words')
    print('--------- Character Count -------')
    for k, v in freq:
        print(f'{k}: {v}')

    print('============= END ===============')

def main():
    if len(sys.argv) < 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    book = sys.argv[1]
    content = get_book_text(book)
    words = get_num_words(content)
    freq = get_num_chars(content)
    sort = sort_chars(freq)
    print_report(book, words, sort)


main()