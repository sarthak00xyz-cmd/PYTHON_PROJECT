students=[]

def add_student():
    id=int(input("Enter your id number : "))
    name=input("Enter your name : ")
    age=int(input("Enter your age : "))
    marks=float(input("Enter your marks : "))

    student={
        "id":id,
        "name":name,
        "age":age,
        "marks":marks,
    }
    students.append(student)

def view_student():
    if len(students)==0:    
        print("no student found")
    else: 
      for student in students:
        print("-" * 30)    
        print("student id",student["id"])
        print("student name",student["name"])
        print("student age",student["age"])
        print("student marks",student["marks"])

while True:
    print("====== student_managment_system======")
    print("1.Enter the student information")
    print("2.view student information")
    print("3.Exits the system")    

    choice=int(input("Enter your choice : "))

    if choice==1:
        add_student()
    elif choice==2:
        view_student()
    elif choice==3:
        print("thank you for using this system")
        break
    else:
        print("invalid number")            

