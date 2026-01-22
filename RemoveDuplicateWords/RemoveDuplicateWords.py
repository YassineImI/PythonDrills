
# solve using nested for loops
def RemoveDup(string):
	words = string.split()
	for i in range(len(words)):
		for j in range(i + 1, len(words)):
			if (words[i] == words[j]):
				words[j] = ""
	return " ".join(words)

# solve using if not in
def RemoveDup1(string):
	words = string.split()
	result = []
	for word in words:
		if word not in result:
			result.append(word)
	return " ".join(result)

#solve using set

def RemoveDup2(string):
	words = set(string.split())
	#print(words)
	#return " ".join(words)
	return " ".join(words)

print(RemoveDup2("yes no yes no hah hah hoho"))