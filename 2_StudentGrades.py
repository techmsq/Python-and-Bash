students = {}

while True:
    print("\n1 Add Student")
    print("2 Update Student Grade")
    print("3 Display All Students")
    print("4 Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        students[name] = grade
        print("Student added successfully.")
        
    elif choice == "2":
        name = input("Enter student name to update: ")
        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print("Grade updated successfully.")
        else:
            print("Student not found.")
            
    elif choice == "3":
        if students:
            print("\nStudent Grades:")
            for name, grade in students.items():
                print(f"{name}: {grade}")
        else:
            print("No students record available.")
            
            
    elif choice == "4":
        print("Exiting the program.")
        break
    
    else:
        print("Invalid choice. Please try again.")  
        
# Explanation:
# A dictionary 'students' is used to store student names and their grades.
# A while loop provides a menu-driven interface for user interaction.
# Based on user input, students can be added, grades updated, or all records displayed.
# The program continues until the user chooses to exit.