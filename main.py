import datetime

name = input("Enter your name: ")
dob_input = input("Enter your date of birth (YYYY-MM-DD): ")
attendance_input = input("Enter your attendance percentage: ")
exam_date_input = input("Enter the exam date (YYYY-MM-DD): ")

dob = datetime.datetime.strptime(dob_input, "%Y-%m-%d").date()
today = datetime.date.today()
exam_date = datetime.datetime.strptime(exam_date_input, "%Y-%m-%d").date()

age = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

attendance = float(attendance_input)

if age >= 18:
    if exam_date > today:
        if attendance >= 75:
            print(f"{name}, you are eligible to take the exam.")
        else:
            print(f"{name}, you are NOT eligible due to low attendance ({attendance}%).")
    else:
        print(f"{name}, you are NOT eligible because the exam date is not in the future.")
else:
    print(f"{name}, you are NOT eligible because you are under 18 (your age: {age}).")
