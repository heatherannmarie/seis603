#You need to write code that applies to the entire paragraph. 
# Look at every word in the paragraph and find "A" or "a" and substitute  with the '@' sign 
# however make sure that the first occurrence of the character "A' or "a" or a single 'a' remains. 

# string = "artificial"

# string = string.replace("a", "@")

# print(string)

# newexample = "A life-sized dummy referred to only as Starman was positioned in the front seat sporting a spacesuit."

# newexample = newexample.replace("a", "@")

# print(newexample)

paragraphexample = '''In a stunt that was supposed to be "silly and fun," per Musk (via NBC Bay AreaLinks to an external site.) SpaceX used the most powerful rocket ever built, the Falcon Heavy, to launch Elon Musk's personal electric sportscar into space. Fittingly, the turbulent Tesla was rocket red and adorned in sci-fi finishes. A life-sized dummy referred to only as Starman was positioned in the front seat sporting a spacesuit. According to CNNLinks to an external site., the sportscar began its orbit to the tune of David Bowie'sLinks to an external site. "Life on Mars?" and was immediately logged into NASA's catalogLinks to an external site. of artificial objects.

Given the utter absence of gravity and the futuristic implications of the experiment, this was giving Marty McFly in "Back to the Future" vibes, at first. But before we start thinking about the future, there is something more immediate to consider ... Where is the Tesla right now?'''

paragraphexample = paragraphexample.replace("a", "@")

print (paragraphexample)


