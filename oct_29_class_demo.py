#infinite loop

# colors = ['red', 'green', 'blue']
# for x in colors:
#   if x == 'red':
#       colors.insert(0, 'orange')
#       print(colors)



# now, using a copy and the slicing operator

colors = ['red', 'green', 'blue']

for x in colors[:]:
    if x == 'red':
        colors.insert(0, 'orange')
print(colors)


first = ['red', 'blue']
second = [1,2,3,4]

for item in first:
    print(item)
    for number in second:
        print("    " + str(number))