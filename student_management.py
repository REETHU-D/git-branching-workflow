students = []
def add_student():
    name= input("Enter student name:")
    student = {"id":len(students)+1,"name":name}
    students.append(student)
    print(" new student registered successfully from feature !")
    #print(students)
def view_student():
    if len(students)==0:
        print("no students found")
    else:
        print("Total students:",len(students))
        for student in students:
            print(student)
def search_student():
    search_name = input("Enter student name to search:")
    found = False
    for student in students:
        if student["name"].lower()==search_name.lower():
            print("student found:",student)
            found = True 
    if not found:
        print("student not found")

#add_student()
#view_student()
#search_student()
while True:
    print("\n1.Add student")
    print("2.view student")
    print("3.search student")
    print("4.exit")
    choice = input("enter your choice:")
    if choice=="1":
        add_student()
    elif choice=="2":
        view_student()
    elif choice=="3":
        search_student()
    elif choice=="4":
        print("Thank You")
        break 
    else:
        print("Invalid choice")