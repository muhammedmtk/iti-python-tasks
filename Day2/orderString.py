def orderString(arg: str):
    lengthStr = len(arg)
    newStr = arg[0]
    arrLen = []
    newStrs = []
    i = 0

    while i < lengthStr - 1:
        if arg[i] <= arg[i + 1]:
            newStr += arg[i + 1]
        else:
            arrLen.append(len(newStr))
            newStrs.append(newStr)
            newStr = arg[i + 1]
        i += 1

    arrLen.append(len(newStr))
    newStrs.append(newStr)

    maxLength = max(arrLen)         
    maxIndex = arrLen.index(maxLength)   
    longestStr = newStrs[maxIndex]  
    return longestStr

print(orderString("abdulrahman"))