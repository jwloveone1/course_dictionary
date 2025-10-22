# This program shows information about a course the user enters

# Course numbers and their room numbers
room_numbers = {
    "CSC101": "3004",
    "CSC102": "4501",
    "CSC103": "6755",
    "NET110": "1244",
    "COM241": "1411"
}

# Course numbers and their instructors
instructors = {
    "CSC101": "Haynes",
    "CSC102": "Alvarado",
    "CSC103": "Rich",
    "NET110": "Burke",
    "COM241": "Lee"
}

# Course numbers and their meeting times
meeting_times = {
    "CSC101": "8:00 a.m.",
    "CSC102": "9:00 a.m.",
    "CSC103": "10:00 a.m.",
    "NET110": "11:00 a.m.",
    "COM241": "1:00 p.m."
}

# Ask the user to type a course number
course = input("Enter a course number (for example: CSC101): ")

# Check if the course exists in the dictionary
if course in room_numbers:
    print()
    print("Course:", course)
    print("Room Number:", room_numbers[course])
    print("Instructor:", instructors[course])
    print("Meeting Time:", meeting_times[course])
else:
    print()
    print("Sorry, that course number was not found.")

