from stats import get_num_words
from stats import get_num_characters
from stats import get_sorted
import sys 

if len(sys.argv) > 2:
    print ("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
elif len(sys.argv) < 2:
    print ("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
    




def main():
    book_path = (sys.argv[1])
    print("============ BOOKBOT ============")
    print(f"Analizyng book found at {book_path}...")
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    print("--------- Word Count -------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    print(get_sorted(text))


def get_book_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()

main()
