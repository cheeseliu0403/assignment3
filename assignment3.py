students = {}
file=open("students.txt","r")

for line in file:
    parts = line.strip().split(",")

    student_id = parts[0]
    last_name = parts[1]
    first_name = parts[2]
    major = parts[3]
    gpa = parts[4]

    students[student_id] = [last_name,first_name,major,gpa]

file.close()

choice = "0"
while choice != "3":
    print("Choose an option:")
    print("1) Search by last Name")
    print("2) Search by Major")
    print("3) Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        search_name = input("Enter last name: ")

        for student_id in students:
            info = students[student_id]

            if info[0] == search_name:
                print(student_id, info[0], info[1], info[2], info[3])
    elif choice == "2":
        search_major = input("Enter major: ")

        for student_id in students:
            info = students[student_id]

            if info[2] == search_major:
                print(student_id, info[0], info[1], info[2], info[3])

    elif choice == "3":
        print("Goodbye")


