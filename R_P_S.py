import random 

print("WELCOME TO THE GAME OF ROCK,PAPER AND SCISSOR \n0=ROCK 1=PAPER -1=SCISSOR")

computer=random.choice([0,1,-1])
you=int(input("Enter your choice : "))
dict={ 0:"Rock" , 1:"Paper" , -1:"scissor"}

print(f"you choose  {dict[you]} \ncomputer choose  {dict[computer]} ")

if(computer==you):
    print(" The Game is draw !!")

else:
    if(computer==0 and you==1 ):
      print("you win !!")

    elif(computer==0 and you==-1 ):
     print("you Lose !!") 

    elif(computer==1 and you==-1 ):
     print("you win !!")

    elif(computer==1 and you==0 ):
     print("you Lose !!")

    elif(computer==-1 and you==0 ):
     print("you win !!")

    elif(computer==-1 and you==1 ):
     print("you Lose !!")  