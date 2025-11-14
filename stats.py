def get_wordcount(text):
	return(len(text.split()))

def get_charcount(text):
	clean_text = text.lower()
	characters = {}
	for char in clean_text:
		if char not in characters:
			characters[char] = 0
		characters[char] += 1
	return(characters)

def sort_by(char_list):
	return char_list["num"]
	
def char_sort(char_dict):
	list_of_dicts = []
	for character, count in char_dict.items():
		if not character.isalpha():
			continue
		list_of_dicts.append({"char": character, "num": count})		
	list_of_dicts.sort(reverse=True, key=sort_by)
	return list_of_dicts	
