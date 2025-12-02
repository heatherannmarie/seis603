# Suppose you have a list that is 11 elements long. 
# How might you remove the last five items from the end of the list and put them at the beginning, keeping the same order?

myList = [1,2,3,4,5,6,7,8,9,10,11]
print(myList)

updatedList = myList[-5:] + myList[:6]
print(updatedList)

# Challenge to me: do it in a way where we don't have to hardcode the list length

# challengeList = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]
# print(challengeList)

# listLength = len(challengeList)
# relevantIndex= listLength - 5

# updatedList = challengeList[-5:] + challengeList[:relevantIndex]
# print(updatedList)