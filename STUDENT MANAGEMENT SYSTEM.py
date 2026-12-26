# STUDENT MANAGEMENT SYSTEM

students = []
FILE_NAME = "students.txt"

# Load Data

def load_data():

    try:
        file = open(FILE_NAME, "r")

        for line in file:

            data = line.strip().split(",")

            if len(data) != 9:
                continue

            student = {
                "Standard": data[0],
                "Name": data[1],
                "Roll": data[2],
                "Age": data[3],
                "Math": int(data[4]),
                "Science": int(data[5]),
                "English": int(data[6]),
                "Hindi": int(data[7]),
                "SocialStudies": int(data[8])
            }

            students.append(student)

        file.close()

    except FileNotFoundError:
        print("No previous data found.")


# Save Data

def save_data():

    try:
        file = open(FILE_NAME, "w")

        for s in students:

            file.write(
                s["Standard"] + "," +
                s["Name"] + "," +
                s["Roll"] + "," +
                str(s["Age"]) + "," +
                str(s["Math"]) + "," +
                str(s["Science"]) + "," +
                str(s["English"]) + "," +
                str(s["Hindi"]) + "," +
                str(s["SocialStudies"]) + "\n"
            )

        file.close()
        print("Data Saved Successfully.")

    except:
        print("Error Saving File")


# Calculate Grade

def calculate_grade(total):

    percentage = total / 5

    if percentage >= 90:
        grade = "A+"

    elif percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    else:
        grade = "F"

    return percentage, grade


# Add Student

def add_student():

    roll = input("Enter Roll No : ")

    for s in students:
        if s["Roll"] == roll:
            print("Roll Number Already Exists.")
            return

    standard = input("Enter Standard : ")
    name = input("Enter Name : ")
    age = input("Enter Age : ")

    math = int(input("Math Marks : "))
    science = int(input("Science Marks : "))
    english = int(input("English Marks : "))
    hindi = int(input("Hindi Marks : "))
    social = int(input("Social Studies Marks : "))

    student = {

        "Standard": standard,
        "Name": name,
        "Roll": roll,
        "Age": age,
        "Math": math,
        "Science": science,
        "English": english,
        "Hindi": hindi,
        "SocialStudies": social

    }

    students.append(student)

    print("Student Added Successfully.")


# View Students

def view_students():

    if len(students) == 0:
        print("No Records Found.")
        return

    print("\n----------------------------------------------")

    for s in students:

        total = s["Math"] + s["Science"] + s["English"] + s["Hindi"] + s["SocialStudies"]

        percentage, grade = calculate_grade(total)

        print("Standard :", s["Standard"])
        print("Name :", s["Name"])
        print("Roll :", s["Roll"])
        print("Age :", s["Age"])
        print("Math :", s["Math"])
        print("Science :", s["Science"])
        print("English :", s["English"])
        print("Hindi :", s["Hindi"])
        print("Social Studies :", s["SocialStudies"])
        print("Total :", total)
        print("Percentage :", round(percentage,2))
        print("Grade :", grade)

        print("----------------------------------------------")


# Search Student

def search_student():

    roll = input("Enter Roll Number : ")

    for s in students:

        if s["Roll"] == roll:

            print(s)

            return

    print("Student Not Found")


# Update Student

def update_student():

    roll = input("Enter Roll Number : ")

    for s in students:

        if s["Roll"] == roll:

            s["Standard"] = input("New Standard : ")
            s["Name"] = input("New Name : ")
            s["Age"] = input("New Age : ")
            s["Math"] = int(input("Math : "))
            s["Science"] = int(input("Science : "))
            s["English"] = int(input("English : "))
            s["Hindi"] = int(input("Hindi : "))
            s["SocialStudies"] = int(input("Social Studies : "))

            print("Record Updated")

            return

    print("Student Not Found")

# Delete Student

def delete_student():

    roll = input("Enter Roll Number : ")

    for s in students:

        if s["Roll"] == roll:

            students.remove(s)

            print("Record Deleted")

            return

    print("Student Not Found")


# Main Program

load_data()

while True:

    print("\n========= STUDENT MANAGEMENT SYSTEM =========")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Save Data")
    print("7. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        save_data()

    elif choice == "7":
        save_data()
        print("Thank You")
        break

    else:
        print("Invalid Choice")