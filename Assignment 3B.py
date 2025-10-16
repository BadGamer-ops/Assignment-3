# Class: CSE 1321L
# Section: B02
# Term: 202508
# Instructor: Sriya Alluri
# Name: Nicholas James Bock
# Assignment#: 3B

print("[Sum of Unique Products of Pairs]")
n = int(input("Enter a number: "))

i = 1
product = 0
total = 0

while i <= n:
    j = 1
    while j <= n:
        duplicate = False
        product = i * j
        a = 1
        while a <= n:
            b = 1
            while b <= n:
                if a == i and b == j or a > i and b < j:
                    break
                if a * b == product:
                    duplicate = True
                b += 1
            a += 1
        if duplicate:
            print(f'({i},{j})={product} (duplicate, ignore)')
        else:
            print(f'({i},{j})={product}')
            total += product
        j += 1
    i += 1
print(f'Sum of unique products: {total}')









