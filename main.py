students =[]

while True:
    print("\n----Student Management System----")
    print("1.Add Student")
    print("2.View Student")
    print("3.Search Student")
    print("4.Exit")

    choice=input("Enter your choice: ")

    if choice=="1":
        name=input("Enter Student Name: ")
        marks=float(input("Enter Student Marks: "))

        student={
            "name" :name,
            "marks":marks
        }
        students.append(student)
        print("Student added sucessfully!")

    elif choice=="2":
        print("\n----Student List----")

        if len(students)==0:
            print("No student found")
        else:
            for student in students:
                print("Name: ",student["name"])
                print("Marks: ",student["marks"])

                if student["marks"]>=40:
                    print("passed")
                else:
                    print("Failed")

    elif choice=="3":
        name=input("Enter Student Name: ")

        found=False
        
        for student in students:
            
            if student["name"].lower()==name.lower():
                print("\n Student is found.")
                print("Name: ",student["name"])
                print("Marks: ",student["marks"])

                found=True
                break
        if not found:
            print("Student is not found.")

    elif choice=="4":
        print("Exit Program")

    else:
        print("Invalid choice!")

        