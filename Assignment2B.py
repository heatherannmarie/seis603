# Declare our list variable
a = [1, 1, 2, 3, 5, 5, 8, 13, 21, 34, 45, 55, 89, 91, 98, 99]
b =[]
print("Starting list:")
print(a)
# Iterate through list and find numbers that are either less than or equal to 34 or equal to 89
for eacha in a:
    if eacha <= 34:
        b.append(eacha)
    elif eacha == 89:
        b.append(eacha)
    else:
        continue
# Print new list
print("Final list:")
print(b)
