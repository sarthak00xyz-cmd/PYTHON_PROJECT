def addition(a,b):
    return a+b

def subtraction(a,b):
    return a-b

def divide(a,b):
    if b==0:
        print("Divison by 0 is not allowed")
    else:
        return a/b    

def multiplication(a,b):
    return a*b

def power(a,b):
    return a**b

while True:
    print("1.addtion")
    print("2.subtraction")
    print("3.divison")
    print("4.multiplication")
    print("5.power")
    print("6.Exit")
  
    choice=input("enter your choice : ")

    if choice=="6":
      print("succesfully exited")
      break

    if choice not in ["1","2","3","4","5","6"]:
     print("❌ Invalid choice. Please enter 1 to 6")
     continue

    try:
      num1=float(input("Enter a first number : "))
      num2=float(input("Enter a second number : "))
    except ValueError:
     print("Invalid number")
     continue

    if choice=="1":
       print("Result :",addition(num1,num2))
    elif choice=="2":
          print("Result :",subtraction(num1,num2))
    elif choice=="3":     
          print("Result :",divide(num1,num2))
    elif choice=="4":    
          print("Result :",multiplication(num1,num2))
    elif choice=="5":    
              print("Result :",power(num1,num2))
   

