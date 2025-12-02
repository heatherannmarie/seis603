from io import StringIO

class StringBuilder:
    _file_str = None

    def __init__(self):
        self._file_str = StringIO()
    
    def Append(self, str):
        self._file_str.write(str)

    def __str__(self):
        return self._file_str.getvalue()        
        

file = open("assignment-data.txt", "r")

reverseString = StringBuilder()
lineList = []

for line in file:
    lineList.insert(0, line)

for line in lineList:
    reverseString.Append(line[::-1])

print(reverseString.__str__())

upperString = StringBuilder()
for eachCharacter in reverseString.__str__():
    upperString.Append(eachCharacter.upper())

print(upperString.__str__())
