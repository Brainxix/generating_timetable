print("         FEDERAL UNIVERSITY OF PORT HARCOURT \n"
      "DEPARTMENT OF ELECTRICAL AND ELECTRONIC ENGINEERING\n"
      "                  EXAM TIMETABLE"
    )
Courses = ["MTH101","CSC101","PHY101","ENG101"]

Student ={}
timetale = {}
conflict= {}

slots = [
    "Monday Morning",
    "Monday Afternoon",
    "Tuesday Morning",
    "Tuesday Afternoon"
]
while True:
    print("What would you like to do:\n"
            '1. Add Course\n'
            '2. Register Student\n'
            '3. Generate Timetable\n'
            '4. View Timetable\n'
            '5. Detect Conflicts\n'
            '6. Exit\n'
        )
    
    user = input("Enter your option:")

    if user == "1":
        course_code = input("Enter your course code: ")
        if course_code in Courses:
            print("Course_code already exit")
        else:
            Courses.append(course_code)
            print(Courses)

    elif user == "2":

        count = 0

        while count < 3:

            user_name = input("Enter your name: ")
            course_code = input("Enter your course(s) code: ").replace(",", " ").split()

            Student[user_name] = course_code

            count += 1

            print("Student registered successfully!")

            choice = input("Register another student? (Y/N): ").upper()

            if choice == "N":
                break

        print(Student)

    elif user == "3":

        # Clear previous data
        conflict = {}
        timetable = {}

        # ======Detect conflicts=====
        for student, courses in Student.items():

            for i in range(len(courses)):

                for j in range(i + 1, len(courses)):

                    course1 = courses[i]
                    course2 = courses[j]

                    if course1 not in conflict:
                        conflict[course1] = []

                    if course2 not in conflict:
                        conflict[course2] = []

                    if course2 not in conflict[course1]:
                        conflict[course1].append(course2)

                    if course1 not in conflict[course2]:
                        conflict[course2].append(course1)

        print("Conflict detection completed.")
        print(conflict, indent = 4)

        # ========Generate timetable=======
        for course in Courses:

            for slot in slots:

                # If slot is empty
                if slot not in timetable:
                    timetable[slot] = [course]
                    break

                # Check for conflicts
                clash = False

                for scheduled_course in timetable[slot]:

                    if scheduled_course in conflict.get(course, []):

                        clash = True
                        break

                # No conflict, add course
                if not clash:
                    timetable[slot].append(course)
                    break

        print("\nTimetable generated successfully!\n")

        for slot, exams in timetable.items():

            print(slot)

            for exam in exams:
                print("   ", exam)

            print()

            # Compare courses[i] with courses[j]
            # Record the conflict
            
            

    elif user == "4":
        if not timetable:
            print('no timetable available\nPlease, Generate the timetable first')
        else:
            print('==========TIMETABLE==========')
            for slots, Courses in timetale.items():
                print(f'\n{slots}\n "-"*len({slots})')
            for course in Courses:
                print(course)
                
        

    elif user == "5":
        for course, clashes in conflict.items():
            for clash in clashes:
                print(course, "cannot be scheduled with", clash)

        print("Detect Conflicts selected")

    elif user == "6":
        print("Exiting...")
        break

    else:
        print("Invalid option")
        