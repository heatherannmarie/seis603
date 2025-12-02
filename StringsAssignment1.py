#Write Python code to count the number of characters (character frequency) in a string.

#Sample String : 'www.Zeegizeegibcat.com'

#Result : {'w':3, '.':2, 'Z':1, 'e':4, 'g':2, 'i':2, 'z':1, 'b':1,'c':2, 'a':1, 't':1, 'o':1, 'm':1}

string = "www.Zeegizeegibcat.com"

characterCount = []

for eachCharacter in string:
    if characterCount.__contains__(eachCharacter + ":" + str(string.count(eachCharacter))):
        continue
    else:
        characterCount.append(eachCharacter + ":" + str(string.count(eachCharacter)))

print(characterCount)