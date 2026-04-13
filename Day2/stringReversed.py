def stringReversed(arg: str):
    while not arg.isalpha():
        arg = input("Please enter valid name: ")
        
    lengthStr = len(arg)
    newStr = ""
    for i in range(lengthStr - 1, -1, -1):
        newStr += arg[i]
        
    return newStr


arg = input("enter valid name:")
print(stringReversed(arg))


