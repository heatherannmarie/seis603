# If you have a list x, write code to safely remove 
# an item from the list if—and only if—the item occurs in the list more than once.
# Sort the shortened list.

# original list
a = [7,8,9,1,1,2,4,5,1,3,4,5,6, 23]
print(a)

#iterate through list and look for duplicates
for eachA in a:
    x = a[eachA]
    if a.count(x) > 1:
        #delete the duplicates, looping through to make sure we get all of them
        c = a.count(x)
        for i in range(c):
            a.remove(x)
    else:
        #ignoring anything that isn't a duplicate
        continue
#print list after deletion to check it
print(a) 
#sort list
a.sort()
#print after sorting to get final product
print(a)