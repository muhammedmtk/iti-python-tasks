sentence = "hello this is iti track opensource"
sentence = sentence.casefold()
targetword="iti"
targerword=targetword.casefold()
count = sentence.split().count(targerword)
print(count)