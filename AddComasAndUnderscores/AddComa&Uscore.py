import string

#my first solution
def AddComasUscores(number):
	string = str(number)
	string = string[::-1]
	mylist = []
	for i in range(len(string)):
		if i and i % 3 == 0:
			mylist.append('_')
		mylist.append(string[i])
	mylist.reverse()
	if len(mylist) >= 4:
		to_take = mylist.index('_')
		mylist[to_take] = ',' 

	result = "".join(mylist)
	return result


# another solution
def AddComasUscores1(number):
	formatted_num = f"{number:,}"
	return(formatted_num)

		 
print(AddComasUscores1(1234))
print(AddComasUscores1(123686465)) #1_236
print(AddComasUscores(1236798)) #1,236_798
print(AddComasUscores(1236798482)) #1,236,798_482