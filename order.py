menu = {
    "pizza": 100,
    "pasta": 80,
    "burger": 50,
    "coffee": 70
}

print("Welcome to the Python Restaurant")
print("Menu:")
for item , price in menu.items():
    print(f"{item}:Rs.{price}")

order_total=0

while True:
    item=input("What would you like to order : ").lower()
    if item in menu:
        order_total+=menu[item]
        print(f"your {item} is added ")
    else:
        print(f"sorry, your {item} is not avaliable")

    another=input("would you like to order something else (yes/no) : ").lower()

    if another!="yes":
     break

if order_total>0:
   print(f"Your total is about Rs.{order_total}")

else:
   print("Thank you for visting our resturant\nCome again  ")