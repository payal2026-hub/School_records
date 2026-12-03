import json
import os


class School:

    database = "data.json"
    students = []

    # Loading existing data
    try:
        with open(database, "r") as fs:
            students = json.load(fs)

    except:
        students = []


    # Saving data
    @classmethod
    def update_data(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.students, fs, indent=4)


    # Adding a student
    def add_student(self):

        student = {
            "roll": input("Enter roll number: "),
            "name": input("Enter student name: "),
            "class": input("Enter class: "),
            "attendance": [],
            "marks": []
        }

        found = False

        for i in School.students:
            if i["roll"] == student["roll"]:
                found = True

        if found:
            print("Roll number already exists.")

        else:
            School.students.append(student)
            School.update_data()
            print("Student added successfully!")


    # Showing all students
    def show_students(self):

        if len(School.students) == 0:
            print("No student records found.")

        else:
            for i in School.students:
                print("-----------------------")
                print("Roll Number:", i["roll"])
                print("Name:", i["name"])
                print("Class:", i["class"])


    # Updating student details
    def update_student(self):

        roll = input("Enter roll number: ")
        found = False

        for i in School.students:

            if i["roll"] == roll:

                found = True

                name = input("Enter new name (leave empty to skip): ")
                class_name = input("Enter new class (leave empty to skip): ")

                if name != "":
                    i["name"] = name

                if class_name != "":
                    i["class"] = class_name

                School.update_data()

                print("Student details updated successfully!")

        if found == False:
            print("Student not found.")


    # Deleting a student
    def delete_student(self):

        roll = input("Enter roll number: ")
        found = False

        for i in School.students:

            if i["roll"] == roll:

                found = True

                check = input("Are you sure you want to delete? (yes/no): ")

                if check == "yes":
                    School.students.remove(i)
                    School.update_data()
                    print("Student deleted successfully!")

                else:
                    print("Deletion cancelled.")

                break

        if found == False:
            print("Student not found.")


    # Marking attendance
    def mark_attendance(self):

        roll = input("Enter roll number: ")
        found = False

        for i in School.students:

            if i["roll"] == roll:

                found = True

                date = input("Enter date (DD-MM-YYYY): ")
                status = input("Enter P for present or A for absent: ")

                if status == "P" or status == "p":
                    attendance = [date, True]

                elif status == "A" or status == "a":
                    attendance = [date, False]

                else:
                    print("Invalid attendance status.")
                    return

                updated = False

                for j in i["attendance"]:

                    if j[0] == date:
                        j[1] = attendance[1]
                        updated = True

                if updated == False:
                    i["attendance"].append(attendance)

                School.update_data()
                print("Attendance marked successfully!")

                break

        if found == False:
            print("Student not found.")


    # Saving examination marks
    def save_marks(self):

        roll = input("Enter roll number: ")
        found = False

        for i in School.students:

            if i["roll"] == roll:

                found = True

                exam = input("Enter exam name: ")
                subject = input("Enter subject name: ")
                marks = float(input("Enter obtained marks: "))
                maximum = float(input("Enter maximum marks: "))

                if maximum <= 0 or marks < 0 or marks > maximum:
                    print("Invalid marks.")
                    return

                record = [exam, subject, marks, maximum]

                i["marks"].append(record)

                School.update_data()

                print("Marks saved successfully!")

                break

        if found == False:
            print("Student not found.")


    # Calculating attendance percentage
    def attendance_percentage(self):

        roll = input("Enter roll number: ")
        found = False

        for i in School.students:

            if i["roll"] == roll:

                found = True

                total = len(i["attendance"])
                present = 0

                for j in i["attendance"]:

                    if j[1] == True:
                        present += 1

                if total == 0:
                    print("No attendance records found.")

                else:
                    percentage = (present / total) * 100
                    print("Attendance Percentage:", round(percentage, 2), "%")

                break

        if found == False:
            print("Student not found.")


    # Calculating marks percentage
    def marks_percentage(self):

        roll = input("Enter roll number: ")
        found = False

        for i in School.students:

            if i["roll"] == roll:

                found = True

                obtained = 0
                maximum = 0

                for j in i["marks"]:
                    obtained += j[2]
                    maximum += j[3]

                if maximum == 0:
                    print("No marks records found.")

                else:
                    percentage = (obtained / maximum) * 100
                    print("Overall Marks Percentage:", round(percentage, 2), "%")

                break

        if found == False:
            print("Student not found.")


# Creating object
user = School()


# Main Menu
while True:

    print("\n========== SCHOOL MANAGEMENT SYSTEM ==========")

    print("1. Add Student")
    print("2. Show All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Mark Attendance")
    print("6. Save Examination Marks")
    print("7. Calculate Attendance Percentage")
    print("8. Calculate Marks Percentage")
    print("0. Exit")

    choice = input("Enter your choice: ")
    print("You selected: ",choice)
    if choice == "1":
        user.add_student()

    elif choice == "2":
        print("Optio 2 selected")
        user.show_students()
        print("Show students funtion completed")

    elif choice == "3":
        user.update_student()

    elif choice == "4":
        user.delete_student()

    elif choice == "5":
        user.mark_attendance()

    elif choice == "6":
        user.save_marks()

    elif choice == "7":
        user.attendance_percentage()

    elif choice == "8":
        user.marks_percentage()

    elif choice == "0":
        print("Thank you for using School Management System!")
        break

    else:
        print("Invalid choice. Please try again.")