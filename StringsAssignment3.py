#The name of this program is Vowel Word Finder - 
# You are to write Python code to find the words that starts with only a few vowels (Aa,Ee, Ii,Oo, Uu) in the given paragraph.
#Then reverse the filtered string

string = "The CIA had already moved to fire more than a dozen officers for working on diversity issues last month, in what amounted to an initial round of mass firings at the agency. Those officers challenged their dismissal in court but were rebuffed by a federal judge who ruled last week that CIA Director John Ratcliffe had the right to fire officers at will."

splitString = string.split()

filteredstring = ""

for eachWord in splitString:
    if eachWord.startswith(("A", "a", "E", "e", "I", "i", "O", "o", "U", "u")):
        filteredstring = filteredstring + " " + eachWord.strip(".")
    else:
        continue

print(filteredstring)

print(filteredstring[::-1])
