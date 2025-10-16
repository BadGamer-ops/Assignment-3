# Class: CSE 1321L
# Section: B02
# Term: 202508
# Instructor: Sriya Alluri
# Name: Nicholas James Bock
# Assignment#: 3A


print("[Pyramid Pattern]")
word = input("Enter a string: ")
length = 0

for char in word:
    length += 1
for i in range(length):
    for j in range(i + 1):
        print(word[j], end="")
    print()





