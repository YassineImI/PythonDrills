def FindLongestWord(string):
	wordList = string.split()
	biggest = ""
	for word in wordList:
		if len(word) > len(biggest):
			biggest = word
	print(biggest)


FindLongestWord("hehe hoho walaaaaa hi")