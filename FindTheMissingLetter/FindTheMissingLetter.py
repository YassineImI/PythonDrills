import string

if __name__ == "__main__":
	def findMissingLetter(given_letters):
		alphabet = "abcdefghijklmnopqrstuvwxyz"
		value = alphabet.find(given_letters)
		if value == -1:
			start = alphabet.index(given_letters[0])
			for letter in alphabet[start:]:
				if letter not in given_letters:
					return letter
		elif value:
			print("No missing letter in the sequence")


	print(findMissingLetter("abcdegi"))
	print(findMissingLetter("egi"))
	print(findMissingLetter("acd"))

