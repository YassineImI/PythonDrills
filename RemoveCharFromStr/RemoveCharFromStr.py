import string

# replace replace builtin function:
def RemoveCharFromStr(string, c):
	new = string.replace(c, "")
	return new

# using string slicing:

def RemoveCharFromStr1(string, c):
	new = []
	for i in range(len(string)):
		if (string[i] != c):
			new.append(string[i])
	return "".join(new)

#using lambda inline function and the filter function
def RemoveCharFromStr2(string, c):
	result = filter(lambda x: x != c, string)
	return "".join(result)

print(RemoveCharFromStr("hewllo world", 'w'))
print(RemoveCharFromStr("hello world", 'e'))
print(RemoveCharFromStr("hello world", 'l'))

print("\n---------------------------------\n")

print(RemoveCharFromStr1("hewllo world", 'w'))
print(RemoveCharFromStr1("hello world", 'e'))
print(RemoveCharFromStr1("hello world", 'l'))

print("\n---------------------------------\n")

print(RemoveCharFromStr2("hewllo world", 'w'))
print(RemoveCharFromStr2("hello world", 'e'))
print(RemoveCharFromStr2("hello world", 'l'))