import csv
from datetime import datetime

FILE_NAME = "attendance.csv"

def mark_attendance():
    name = input("Enter student name: ")
    status = input("Enter attendance (P/A): ").upper()

    if status not in ["P", "A"]:
        print("Invalid attendance status.")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, date, status])

    print("Attendance marked successfully.")

def view_attendance():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            records = list(reader)

            if not records:
                print("No attendance records found.")
                return

            print("\nAttendance Records")
            for record in records:
                print(f"Name: {record[0]} | Date: {record[1]} | Status: {record[2]}")
    except FileNotFoundError:
        print("No attendance records found.")

def attendance_percentage():
    name = input("Enter student name: ")
    present = 0
    total = 0

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for record in reader:
                if record[0].lower() == name.lower():
                    total += 1
                    if record[2] == "P":
                        present += 1

        if total == 0:
            print("No records found.")
        else:
            percentage = (present / total) * 100
            print(f"Attendance: {percentage:.2f}%")
    except FileNotFoundError:
        print("No attendance records found.")

while True:
    print("\nAttendance Tracker")
    print("1. Mark Attendance")
    print("2. View Attendance")
    print("3. Check Attendance Percentage")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        mark_attendance()
    elif choice == "2":
        view_attendance()
    elif choice == "3":
        attendance_percentage()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice.")
