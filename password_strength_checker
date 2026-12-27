password = input("Enter a test password: ")

has_number = False
has_upper = False
has_symbol = False

for char in password:
    if char.isdigit():
        has_number = True
    if char.isupper():
        has_upper = True
    if char.isalnum():
        has_symbol = True

score = 0
# add 1 to score for each check that passes, including length
if len(password) >= 12:
    score += 1
if has_number:
    score += 1
if has_upper:
    score += 1
if has_symbol:
    score += 1
    
# print Weak, Okay or Strong based on score
if score <= 2:
    print("Weak")
if score == 3:
    print("Okay")
if score == 4:
    print("Strong")
