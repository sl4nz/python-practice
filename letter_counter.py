
while True:
    word = input("Enter a word (or quit): ")
    if word == "quit":
        break
    
    letter = input("Letter to find: ")
    count = 0
    
    for char in word:
        if char == letter:
            count += 1
            
    print(f"{letter} appears {count} times in the word {word}")