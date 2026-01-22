

def convert(number):
	result = []
	for num in str(number):
		result.insert(0, int(num))
	return result

#optimised solution:
def convert1(n):
	return ([int(num) for num in str(n)[::-1]])

print(convert(564987654))
print(convert1(529132))