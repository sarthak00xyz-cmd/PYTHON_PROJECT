# The code is about the missing word find game (kind of puzzel game)

word="rock"
guessed="" 
chances=5

print("Welcome to Hangman Game ")

while chances>0:
    display=""

    for letter in word:
        if letter in guessed:
            display+=letter
        else:
            display+="_"

    print("word :", display)

    if display==word:
        print("you win !")
        break  

    guess=input("Guess the letter : ")
    guessed+=guess

    if guess not in word:
        chances-=1
        print("Wrong Guess")
        print("Chances Left",chances)

if chances==0:
    print("You Lost !!")
    print("The word was",word)     