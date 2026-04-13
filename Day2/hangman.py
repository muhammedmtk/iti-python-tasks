import random

numberOfTimes = 7
words = ["apple" , "orange" , "python" , "java" , "hangman"]
name = input("Enter your name:")
print("Welcome "+name)
HangmanWord = random.choice(words).lower()
lengthOfHangmanWord = len(HangmanWord)
listToShowToUser = ["_"] * lengthOfHangmanWord
print(listToShowToUser)

while numberOfTimes > 0:
        guessedLetter = ""
        while not guessedLetter.isalpha() or len(guessedLetter) != 1:
            guessedLetter = input("Guess the letter:").lower()
        if guessedLetter in HangmanWord:
            for i in range (lengthOfHangmanWord):
                if guessedLetter == HangmanWord[i] :
                    listToShowToUser[i] = guessedLetter
                    print(listToShowToUser)
            if "_" not in listToShowToUser:
                print("You won")
                break
        else:
            numberOfTimes -= 1
            print("Wrong guess")
            print("Remaining tries:", numberOfTimes)
if "_" in listToShowToUser and numberOfTimes == 0:
    print("You lost the world is: ",HangmanWord)
        
            
      