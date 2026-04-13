vowels = ['a','i','u','e','o']
inputword = []
for i in range(10) :
    word = input("Enter word: ")
    inputword.append(word)
    
result = ""
for i in range(len(inputword)):
    if inputword[i] not in vowels:
        result = result + inputword[i]
        

print("\nAfter removing Vowels: ", result)