import random

n=random.randint(1,100)
a=-1
guesses=0

while(a!=n):
    a=int(input("Guess the number : "))
    if(a<n):
        print("Guess the higher number")
        guesses+=1
    if(a>n):
            print("Guess the Lower number")
            guesses+=1

print(f"Your have gussed the number {n} correctly in {guesses} gusses")