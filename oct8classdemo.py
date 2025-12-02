string = "this is a test"

x = string.split()

string = "-".join(x)

print(string)


y = int("123")
print(y)

a = 123.456
print(int(a))


b = " Hello, World\t\t "
print(b.strip())

c = "    geeks for geeks    "
print(c)
print(c.strip())
print(c.strip(" geeks"))

d = " the King has the largest army in the world the"
print(d.strip(" the"))

e = "(name, date) \n"
print(e.strip("(,) \n"))

s = "this is so cool's"
print(str.capwords(s))