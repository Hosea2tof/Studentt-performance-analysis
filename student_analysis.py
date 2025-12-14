# ================================
# GSE301 DATA SCIENCE PROJECT
# Student Academic Performance Analysis System
# ================================

# ---- Student Basic Information ----
student_name = "Tofunmi Folorunsho"     # string
matric_number = "22/30GD091"            # string
age = 22                               # integer
cgpa = 4.91                            # float
is_active = True                      # boolean

# ---- Academic Records ----
courses_registered = ["Thermodynamics", "Fluid Mechanics", "Heat Transfer"]  # list

grades = {
    "Thermodynamics": "A",
    "Fluid Mechanics": "A",
    "Heat Transfer": "A"
}  # dictionary

# ---- Display Student Information ----
print("Student Name:", student_name)
print("Matric Number:", matric_number)
print("Age:", age)
print("CGPA:", cgpa)
print("Active Status:", is_active)
print("Courses Registered:", courses_registered)
print("Grades:", grades)
# ================================

# List of student names
student_names = ["Tofunmi Folorunsho", "Adebayo Adekunle", "Fatima Bello", "Chidi Okafor", "Emeka Nwosu"]

# Matric numbers
matric_numbers = ["22/30GD091", "22/30GD092", "22/30GD093", "22/30GD094", "22/30GD095"]

# Ages
ages = [22, 21, 23, 22, 24]

# CGPAs
cgpas = [4.91, 4.35, 4.70, 3.95, 4.20]

# Active status
is_active = [True, True, False, True, True]

# Courses registered for each student (nested lists)
courses_registered = [
    ["Thermodynamics", "Fluid Mechanics", "Heat Transfer"],
    ["Mathematics", "Mechanics", "Programming"],
    ["Chemistry", "Physics", "Thermodynamics"],
    ["Fluid Mechanics", "Dynamics", "Statistics"],
    ["Thermodynamics", "Machine Design", "Materials"]
]

# Grades for each student (list of dictionaries)
grades_list = [
    {"Thermodynamics": "A", "Fluid Mechanics": "A", "Heat Transfer": "A"},
    {"Mathematics": "B", "Mechanics": "A", "Programming": "A"},
    {"Chemistry": "A", "Physics": "B", "Thermodynamics": "A"},
    {"Fluid Mechanics": "C", "Dynamics": "B", "Statistics": "A"},
    {"Thermodynamics": "A", "Machine Design": "B", "Materials": "B"}
]
# ================================

for i in range(len(student_names)):
    print("\n--- Student", i+1, "---")
    print("Name:", student_names[i])
    print("Matric Number:", matric_numbers[i])
    print("Age:", ages[i])
    print("CGPA:", cgpas[i])
    print("Active Status:", is_active[i])
    print("Courses Registered:", courses_registered[i])
    print("Grades:", grades_list[i])
    print("\n-----------------------------")
    # ================================
def grade_to_point(grade):
    """
    Convert letter grade to numeric point
    """
    match grade.upper():  # using MATCH CASE
        case "A":
            return 5
        case "B":
            return 4
        case "C":
            return 3
        case "D":
            return 2
        case "F":
            return 0
        case _:
            return 0  # unknown grade defaults to 0

def get_student_index():
    """
    Ask user for student number to process
    """
    while True:
        try:
            index = int(input(f"Enter student number (1-{len(student_names)}): "))
            if 1 <= index <= len(student_names):
                return index - 1
            else:
                print("Number out of range. Try again.")
        except ValueError:
            print("Invalid input. Enter an integer.")

# ================================

# Example: List slicing
first_three_students = student_names[:3]  # first 3 students
print("\nFirst three students:", first_three_students)

# Example: Set operations - all unique courses across students
all_courses = set()
for courses in courses_registered:
    all_courses.update(courses)
print("All unique courses across students:", all_courses)

# Optional Analysis: Calculate numeric CGPA from grades
calculated_cgpas = []
for student_grades in grades_list:
    total_points = sum([grade_to_point(g) for g in student_grades.values()])
    cgpa = total_points / len(student_grades)
    calculated_cgpas.append(round(cgpa, 2))

print("\nCalculated CGPAs from grades:", calculated_cgpas)

# ================================

def display_student(index):
    """
    Display details of one student
    """
    print("\n--- Student", index+1, "---")
    print("Name:", student_names[index])
    print("Matric Number:", matric_numbers[index])
    print("Age:", ages[index])
    print("Active Status:", is_active[index])
    print("Courses Registered:", courses_registered[index])
    print("Grades:", grades_list[index])
    print("Calculated CGPA:", calculated_cgpas[index])

def graduation_eligibility(index):
    """
    Check if student is eligible for graduation
    """
    if calculated_cgpas[index] >= 3.5 and is_active[index]:
        print(student_names[index], "is eligible for graduation 🎓")
    else:
        print(student_names[index], "is NOT eligible for graduation ❌")

# Interactive console menu
def menu():
    while True:
        print("\n=== STUDENT SYSTEM MENU ===")
        print("1. Display a student")
        print("2. Display all students")
        print("3. Check graduation eligibility")
        print("4. List students above CGPA 4.0")
        print("5. Exit")
        choice = input("Enter choice (1-5): ")
        
        match choice:
            case "1":
                idx = get_student_index()
                display_student(idx)
            case "2":
                for i in range(len(student_names)):
                    display_student(i)
            case "3":
                idx = get_student_index()
                graduation_eligibility(idx)
            case "4":
                print("Students with CGPA > 4.0:")
                for i, cg in enumerate(calculated_cgpas):
                    if cg > 4.0:
                        print("-", student_names[i], "(CGPA:", cg, ")")
            case "5":
                print("Exiting system. Goodbye!")
                break
            case _:
                print("Invalid choice. Try again.")

# Run the interactive menu
menu()

# ================================

# Loop through nested dictionaries
print("\nStudents who scored A in all courses:")
for i, grades_dict in enumerate(grades_list):
    if all(g == "A" for g in grades_dict.values()):
        print("-", student_names[i])

# Detect data types using match case
print("\nData types for first student:")
first_student_data = [student_names[0], matric_numbers[0], ages[0], cgpas[0], is_active[0], courses_registered[0], grades_list[0]]
for item in first_student_data:
    match type(item).__name__:
        case "str":
            print(item, "is a string")
        case "int":
            print(item, "is an integer")
        case "float":
            print(item, "is a float")
        case "bool":
            print(item, "is a boolean")
        case "list":
            print(item, "is a list")
        case "dict":
            print(item, "is a dictionary")