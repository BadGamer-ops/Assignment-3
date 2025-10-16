# Class: CSE 1321L
# Section: B02
# Term: 202508
# Instructor: Sriya Alluri
# Name: Nicholas James Bock
# Assignment#: 3C


print("[Welcome to the Letter Frequency Quiz]")
sentence = input("Enter a sentence (lowercase letters only): ")

# hey how are you

letter = 0

duplicate = ''
start = True

while start == True:
    for char in sentence:
        if char in duplicate:
            continue
        if char == " ":
            continue
        for i in sentence:
            if char == " ":
                continue
            if i == char:
                letter += 1
        while True:
            guess = int(input(f"Guess the frequency of letter {char} "))
            if guess == letter:
                print("Correct!")
                duplicate += char
                letter = 0
                break
            elif guess > letter:
                print("Too high!")
            elif guess < letter:
                print("Too low!")
    start = False
    print("Congratulations! You completed the quiz.")













