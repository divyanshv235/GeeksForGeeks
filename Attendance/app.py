participants = {}

def register_participant():
    participant_id = input("Enter Participant ID: ").strip()
    name = input("Enter Participant Name: ").strip()

    if not participant_id or not name:
        print("Participant ID and Name are required.")
        return

    if participant_id in participants:
        print("Participant ID already registered.")
        return

    participants[participant_id] = {
        "name": name,
        "attendance": None
    }

    print("Participant registered successfully.")

def mark_attendance():
    if not participants:
        print("No participants registered.")
        return

    participant_id = input("Enter Participant ID: ").strip()

    if participant_id not in participants:
        print("Participant not found.")
        return

    status = input("Enter attendance (P for Present / A for Absent): ").strip().upper()

    if status == "P":
        participants[participant_id]["attendance"] = "Present"
        print("Attendance marked as Present.")
    elif status == "A":
        participants[participant_id]["attendance"] = "Absent"
        print("Attendance marked as Absent.")
    else:
        print("Invalid attendance status.")

def view_attendance():
    if not participants:
        print("No participants registered.")
        return

    print("\nAttendance Status")
    print("-" * 55)
    print(f"{'Participant ID':<18}{'Name':<20}{'Status'}")
    print("-" * 55)

    for participant_id, details in participants.items():
        status = details["attendance"] if details["attendance"] else "Not Marked"
        print(f"{participant_id:<18}{details['name']:<20}{status}")

    print("-" * 55)

def attendance_summary():
    present = 0
    absent = 0

    for details in participants.values():
        if details["attendance"] == "Present":
            present += 1
        elif details["attendance"] == "Absent":
            absent += 1

    print("\nAttendance Summary")
    print("-" * 25)
    print(f"Total Present: {present}")
    print(f"Total Absent: {absent}")

def main():
    while True:
        print("\nAttendance Tracker")
        print("1. Register Participant")
        print("2. Mark Attendance")
        print("3. View Attendance")
        print("4. View Attendance Summary")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_participant()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            attendance_summary()
        elif choice == "5":
            print("Thank you for using Attendance Tracker.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
    print("-" * 55)
