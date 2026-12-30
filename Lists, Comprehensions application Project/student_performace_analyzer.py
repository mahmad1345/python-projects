
# Store students in a list containing dictionaries:

students = [
    {"name": "Ahmad", "marks": [85, 78, 92]},
    {"name": "Ali", "marks": [45, 60, 55]},
    {"name": "Maryam", "marks": [90, 95, 88]},
    {"name": "Erum", "marks": [35, 40, 42]}
]


# Function to display student results
def display_student():

    print("\n------ Student Results ------")

    for student in students:
        total = 0
        for mark in student["marks"]:
            total = total + mark
        avg = total / len(student["marks"])

        # Print student information
        print("\nStudent Name:", student["name"])
        print("Student Marks:", student["marks"])
        print("Student Average:", avg)

        # Finalize student status
        if avg >= 50:
            print("Status: Passed")
        else:
            print("Status: Failed")


# Function to find highest scorer
def highest_scores():

    highest_avg = 0
    topper_name = ""

    for student in students:

        total = 0

        for mark in student["marks"]:
            total = total + mark

        avg = total / len(student["marks"])

        if avg > highest_avg:
            highest_avg = avg
            topper_name = student["name"]

    print("\n------ Topper ------")
    print("Topper's Name:", topper_name)
    print("Highest Average:", highest_avg)


# Function to display passed students
def passed_student():

    print("\n------ Passed Students ------")

    for student in students:

        total = 0

        for mark in student["marks"]:
            total = total + mark

        avg = total / len(student["marks"])

        if avg >= 50:
            print(student["name"])


# Running functions
display_student()
highest_scores()
passed_student()
