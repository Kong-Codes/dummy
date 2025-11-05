# Student Record system
from typing import Dict, List, Tuple

# Data Store
students: Dict[str, Dict] = {
    "STU001": {
        'name': 'Harry',
        'age': 20,
        'scores': [66, 77, 88],
        'seat': (4, 7),
        'courses': ['Python101', 'DataSci', 'DataEng'],
        'graduated': False
    },
    "STU002": {
        'name': 'Maro',
        'age': 20,
        'scores': [67, 57, 87],
        'seat': (4, 5),
        'courses': ['Python101', 'DataSci', 'DataEng'],
        'graduated': False
    },
    "STU003": {
        'name': 'Authurn',
        'age': 20,
        'scores': [69, 79, 89],
        'seat': (4, 7),
        'courses': ['Python101', 'DataSci', 'DataEng'],
        'graduated': False
    }
}


# Helper Functions
# average functions
def avg(scores: List[float]) -> float:
    return round(sum(scores) / len(scores), 2) if scores else 0.0


# Student checker
def student_exists(sid: str) -> bool:
    return sid in students


# Print Format
def format_student(sid: str):
    s = students[sid]
    return (
        f"\nID: {sid}\n"
        f"Name: {s['name']}\n"
        f"Age: {s['age']}\n"
        f"Scores: {s['scores']} | with an average of {avg(s['scores'])} \n"
        f"Seat row: {s['seat'][0]}, Seat No: {s['seat'][1]}\n"
        f"Courses: {s['courses']}\n"
        f"Graduated: {s['graduated']}"
    )


# CRUD (create, read, update, delete)

def create_student(sid: str, name: str, age: int, seat: Tuple[int, int]):
    if student_exists(sid):
        print(f"Student with id: {sid} already exists")
        return
    students[sid] = {
        'name': name,
        'age': age,
        'scores': [],
        'seat': seat,
        'courses': [],
        'graduated': False
    }
    print(f"New student with ID:{sid} has been created successfully")


def read_students(sid: str):
    if student_exists(sid):
        print(format_student(sid))
    else:
        print(f"This student ID:{sid} does not exist")

def list_students():
    for sid in students:
        print(format_student(sid))
        print("-----")


def update_student(sid: str, name: str = None, age: int = None, seat: Tuple[int, int] = None, graduated: bool = None):
    if not student_exists(sid):
        print(f"Student wit ID: {sid} does not exist")
        return
    s = students[sid]
    if name is not None:
        s['name'] = name
    if age is not None:
        s['age'] = age
    if seat is not None:
        s['seat'] = seat
    if graduated is not None:
        s['graduated'] = graduated
    print(f"Student with ID: {sid} has been updated successfully")


def delete_student(sid: str):
    if student_exists(sid):
        del students[sid]
    else:
        print(f"This student ID:{sid} does not exist")


# Student Functionality
def add_course(sid, course):
    if student_exists(sid):
        students[sid]['courses'].append(course)
        print(f"{course} has been added succesfully")
    else:
        print(f"Student wit ID: {sid} does not exist")


def remove_course(sid, index):
    if student_exists(sid):
        c = students[sid]['courses']
        if 0 <= index <= len(c):
            removed = c.pop(index)
            print(f"Course: {removed} has been removed succesfully")


# Organisaton Functionality
def add_score(sid, score):
    if student_exists(sid):
        if 0 <= score <= 100:
            students[sid]['scores'].append(score)
            print(f"Score has been updated")
        else:
            print("Score must be betwwen 0 and 100")
    else:
        print(f"Student wit ID: {sid} does not exist")


def remove_score(sid, index):
    if student_exists(sid):
        s = students[sid]['scores']
        if 0 <= index <= len(s):
            removed = s.pop(index)
            print(f"Score: {removed} has been removed succesfully")


def main():
    while True:
        print("=====Student Management System=====")
        print("1) Create student")
        print("2) Read student")
        print("3) Update student")
        print("4) Delete Student")
        print("5) Add score/ Remove score")
        print("6) Add course/ Remove course")
        print("7) List all students")
        print("0) Exit")

        choice = int(input("Select Option: ").strip())

        if choice == 1:
            sid = input('ID: ').strip()
            name = input('Name: ').strip()
            try:
                age = int(input('Age: ').strip())
                seat_row = int(input('seat_row: ').strip())
                seat_no = int(input('seat_no: ').strip())
            except ValueError:
                print("Age/Seat expected an integer")
                continue
            create_student(sid, name, age, (seat_row, seat_no))
        elif choice == 2:
            sid = input('ID: ').strip()
            read_students(sid)
        elif choice == 3:
            print("You can leave the spaces blank if you dont want to change anything for the specific variable.")
            sid = input('ID: ').strip()
            if not student_exists(sid):
                print(f"{sid} Not found")
            name = input('Name: ').strip()
            age = input('Age: ').strip()
            seat_row = input('seat_row: ').strip()
            seat_no = input('seat_no: ').strip()
            graduated = input("Graduted? y/n")

            age = int(age) if age else None
            print(age)
            seat = (int(seat_row), int(seat_no)) if seat_row and seat_no else None

            if graduated == "y":
                graduated = True
            elif graduated == "n":
                graduated = False
            else:
                graduated = None
            update_student(sid, name, age, seat, graduated)
        elif choice == 4:
            sid = input('ID: ').strip()
            delete_student(sid)
        elif choice == 5:
            sid = input('ID: ').strip()
            if not student_exists(sid):
                print(f"{sid} Not found")
                continue
            sub = input("a) add score, b) remove sccore: ")
            if sub == "a":
                try:
                    score = float(input("Score (0-100): "))
                except ValueError:
                    print("Inavild input expcted a float/integer")
                    continue
                add_score(sid, score)
            elif sub == "b":
                try:
                    index = int(input("Which index(0-based) do you want to remove? "))
                except ValueError:
                    print("Inavild input expcted a float/integer")
                    continue
                remove_score(sid, index)
        elif choice == 6:
            sid = input('ID: ').strip()
            if not student_exists(sid):
                print(f"{sid} Not found")
                continue
            sub = input("a) add course, b) remove course")
            if sub == "a":
                course = input("Which would you like you add? ")
                add_course(sid, course)
            elif sub == "b":
                try:
                    index = int(input("Which index(0-based) do you want to remove? "))
                except ValueError:
                    print("Inavild input expcted a float/integer")
                    continue
                remove_course(sid, index)
        elif choice == 7:
            list_students()
        elif choice == 0:
            print("Goodbye")
            break
        else:
            print("Wrong input try again")


if __name__ == "__main__":
    main()


# core funtionalities you need for the library manager
# ADD BOOK
# LIST BOOKS
#
# CHECKOUT BOOK
# RETURN BOOKS
# OVERDUE BOOKS
