import random
n = random.randint(1 , 100)

print("\\\ YOU AREE PLAYING A GUESSING GAME///")
a = -1
guesses = 0
while (a!= 0 ):
    
    a = int(input("Guess the number:"))
    if (a>n):
        print("Lower number please!")
        guesses += 1
    elif(a<n):
        print("Higher number please!")
        guesses += 1
    else:
        guesses += 1
        print(f"CONGRATULATIONS!!! You have guessesd the number {n} correctly in  {guesses} attempts")
        break

print("THANKS FOR PLAYING THIS GAME  XD")