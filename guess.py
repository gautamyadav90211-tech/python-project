# number guessing game
import random
number = (1, 100)

# take input from user than apply on if else condition
n = int(input("enter a number: "))
if n == number:
    print("its correct guess")
elif n > number:
    print("choose lower") 
else:
    print("CHOOSE HIGER")