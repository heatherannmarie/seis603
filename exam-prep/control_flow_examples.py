number=21
if number%2==1:
    print("odd")
else:
    print("even")
print(number)


age = int(input('Enter your age: ')) 
if age > 18: 
	if age > 80: 
		print('Sorry you are 80 or above') 
	else: 
		print('Welcome, you are of the right age!') 
else: 
	print('You are too young, go away!')
	

user_input = int(input('Enter your lucky number between 1  and 5\n'))

match user_input:
    case 1:
	    print("you will have a new house.")
    case 2:
        print('you will receive good news')
    case 3:
	    print('you will get a nice car')
    case 4:
	    print('you might face your fear this week')
    case 5:
	    print('you will get a pet')


# Iterate until x becomes 0
x = 6
while x:
    print(x)
    x -= 1
# Prints 6 5 4 3 2 1

# Iterate until list is empty
L = ['red', 'green', 'blue']
while L:
    print(L.pop())
# Prints blue green red

# Iterate until string is empty
x = 'blue'
while x:
    print(x)
    x = x[1:]
# Prints blue
# Prints lue
# Prints ue
# Prints e

# Exit when x becomes 3
x = 6
while x:
    print(x)
    x -= 1 #Also means x = x-1
    if x == 3:
        break
# Prints 6 5 4

# Skip odd numbers
x = 6
while x:
	x -= 1
	if x % 2 != 0:
		continue
	print(x)
# Prints 4 2 0

x = 6
while x:
    print(x)
    x -= 1
else:
    print('Done!')
# Prints 6 5 4 3 2 1
# Prints Done!

# Iterate through a list
colors = ['red', 'green', 'blue', 'yellow']
for x in colors:
    print(x)
# Prints red green blue yellow

# Iterate through a string
S = 'python'
for x in S:
    print(x)
# Prints p y t h o n

# Break the loop at 'blue'
colors = ['red', 'green', 'blue', 'yellow']
for x in colors:
    if x == 'blue':
        break
    print(x)
# Prints red green

# Skip 'blue'
colors = ['red', 'green', 'blue', 'yellow']
for x in colors:
    if x == 'blue':
        continue
    print(x)
# Prints red green yellow

colors = ['red', 'green', 'blue', 'yellow']
for x in colors:
    print(x)
else:
    print('Done!')
# Prints red green blue yellow
# Prints Done!

# Generate a sequence of numbers from 0 6
for x in range(7):
    print(x)
# Prints 0 1 2 3 4 5 6

# Generate a sequence of numbers from 2 to 6
for x in range(2, 7):
    print(x)
# Prints 2 3 4 5 6
