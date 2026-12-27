# Python Practice

Small programs I made while learning Python.

## Projects

### Letter counter (`letter_counter.py`)
Counts how many times a letter appears in a word. It keeps asking until you type `quit`. Matching is case-sensitive, so `A` and `a` count as different letters.

```
Enter a word (or quit): banana
Letter to find: a
a appears 3 times in the word banana
```

### Calculator (`calculator.py`)
Adds, subtracts, multiplies or divides two numbers, and won't divide by zero.

```
Enter first number: 10
Enter operator: /
Enter second number: 4
2.5
```

### Password strength checker ('password_strength_checker.py')
Rates a password as Weak, Okay or Strong based on its length, numbers, uppercase letters and symbols. It's a learning project, so don't enter real passwords.

```
Enter a test password: Abcdefgh123!
Strong
```

### Dice roller ('dice_roll.py)
Computer picks a random number from 1 to 6, you roll the dice.

```
Press Enter to roll (or type quit): 
You rolled 4!
```

## How to run
You need Python 3. Run any program like this:

```bash
python3 calculator.py
```

## What I learned
- Using `while` and `for` loops
- Making decisions with `if`, `elif` and `else`
- Getting user input and converting it to numbers
- Random numbers with `random`
