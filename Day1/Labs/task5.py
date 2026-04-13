sentence = "this is python course"
letter = sentence.index("i")
print(letter)


target_letter ="i"
for char in sentence:
    if target_letter in sentence:
        print(f"Found '{target_letter}' at index {sentence.index(char)}")