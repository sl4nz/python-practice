import random

while True:
    choice = input("Press Enter to roll (or type quit): ")
    if choice == "quit":
        break

    # pick a random number from 1 to 6 with random.randint
    number = random.randint(1,6)
    # print it
    print(f"You rolled {number}!")
