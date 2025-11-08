# The Perfect Number Guessing Game

import random
n = random.randint(1, 100)
a = -1

guess = 1

while(a != n):
  a = int(input("Guess a Number : "))

  if(a < n):
    print("Higher Number Please")
    guess += 1
  elif(a > n):
    print("Lower Number Please")
    guess += 1


print(f"You Guessed the Number {n} in {guess} Guesses ")