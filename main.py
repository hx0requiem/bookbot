from stats import get_wordcount, get_charcount, char_sort
import sys

def get_book_text(filepath):
	with open(filepath) as f:
		contents = f.read()
	return contents

def main():
	if len(sys.argv) == 2:
		filepath = sys.argv[1]
		text = get_book_text(filepath)
		wordcount = get_wordcount(text)
		charcount = get_charcount(text)
		sorted_charcount = char_sort(charcount)
		print_report(filepath, wordcount, sorted_charcount)	
	elif len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)

	
def print_report(filepath, wordcount, sorted_charcount):
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {filepath}...")
	print("----------- Word Count ----------")
	print(f"Found {wordcount} total words")
	print("--------- Character Count -------")
	for entry in sorted_charcount:
		print(f"{entry['char']}: {entry['num']}")
	print("============= END ===============")


if __name__ == "__main__":
	main()
