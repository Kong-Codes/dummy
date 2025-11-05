# =========================
# Student Profile System
# CRUD + Scores + Courses
# Uses: if/elif/else, and/or, for, while, break/continue/pass,
#       functions, filter/map/lambda, f-strings, all core data types
# =========================

from typing import Dict, List, Set, Tuple

# ---- Data Store ----
# students: Dict[str, Dict]
students: Dict[str, Dict] = {
    "STU001": {
        "name": "Amina",
        "age": 20,
        "scores": [88, 92, 79],
        "seat": (4, 7),               # Tuple
        "courses": {"Python101", "DataSci", "Physics"},  # Set (unique values)
        "graduated": False            # Boolean
    },
    "STU002": {
        "name": "Sam",
        "age": 22,
        "scores": [75, 81, 90],
        "seat": (2, 3),
        "courses": {"Python101", "WebDev"},
        "graduated": False
    }
}

# ---- Helpers ----
def avg(scores: List[float]) -> float:
    return round(sum(scores) / len(scores), 2) if scores else 0.0

def avg(scores: List[float]) -> float:
    return round(sum(scores) / len(scores), 2) if scores else 0.0

def student_exists(student_id: str) -> bool:
    return student_id in students

def format_student(student_id: str) -> str:
    s = students[student_id]
    return (
        f"\nID: {student_id}\n"
        f"Name: {s['name']}\n"
        f"Age: {s['age']}\n"
        f"Seat: Row {s['seat'][0]}, Col {s['seat'][1]}\n"
        f"Courses: {', '.join(sorted(s['courses'])) or '(none)'}\n"
        f"Scores: {s['scores'] or '(none)'} | Avg: {avg(s['scores'])}\n"
        f"Graduated: {s['graduated']}\n"
    )

# ---- CRUD ----
def create_student(student_id: str, name: str, age: int, seat: Tuple[int, int]):
    if student_exists(student_id):
        print(f"[WARN] Student {student_id} already exists.")
        return
    students[student_id] = {
        "name": name,
        "age": age,
        "scores": [],
        "seat": seat,
        "courses": set(),
        "graduated": False
    }
    print(f"[OK] Created student {student_id}.")

def read_student(student_id: str):
    if student_exists(student_id):
        print(format_student(student_id))
    else:
        print(f"[ERR] Student {student_id} not found.")

def update_student(student_id: str, name: str = None, age: int = None,
                   seat: Tuple[int, int] = None, graduated: bool = None):
    if not student_exists(student_id):
        print(f"[ERR] Student {student_id} not found.")
        return
    s = students[student_id]
    if name is not None:
        s["name"] = name
    if age is not None:
        s["age"] = age
    if seat is not None:
        s["seat"] = seat
    if graduated is not None:
        s["graduated"] = graduated
    print(f"[OK] Updated student {student_id}.")

def delete_student(student_id: str):
    if student_exists(student_id):
        del students[student_id]
        print(f"[OK] Deleted student {student_id}.")
    else:
        print(f"[ERR] Student {student_id} not found.")

# ---- Scores & Courses ----
def add_score(student_id: str, score: float):
    if not student_exists(student_id):
        print(f"[ERR] Student {student_id} not found.")
        return
    if 0 <= score <= 100:
        students[student_id]["scores"].append(score)
        print(f"[OK] Added score {score} to {student_id}. New avg: {avg(students[student_id]['scores'])}")
    else:
        print("[ERR] Score must be between 0 and 100.")

def remove_score(student_id: str, index: int):
    if not student_exists(student_id):
        print(f"[ERR] Student {student_id} not found.")
        return
    scores = students[student_id]["scores"]
    if 0 <= index < len(scores):
        removed = scores.pop(index)
        print(f"[OK] Removed score {removed} from {student_id}.")
    else:
        print("[ERR] Invalid score index.")

def add_course(student_id: str, course: str):
    if not student_exists(student_id):
        print(f"[ERR] Student {student_id} not found.")
        return
    students[student_id]["courses"].add(course)
    print(f"[OK] Added course '{course}' to {student_id}.")

def remove_course(student_id: str, course: str):
    if not student_exists(student_id):
        print(f"[ERR] Student {student_id} not found.")
        return
    if course in students[student_id]["courses"]:
        students[student_id]["courses"].remove(course)
        print(f"[OK] Removed course '{course}' from {student_id}.")
    else:
        print("[WARN] Course not found for this student.")

# ---- Queries using filter/map/lambda ----
def top_students(threshold: float = 85.0) -> List[str]:
    # filter + lambda
    ids = list(filter(lambda sid: avg(students[sid]["scores"]) >= threshold, students))
    return ids

def names_summary() -> List[str]:
    # map + lambda
    return list(map(lambda sid: f"{sid} - {students[sid]['name']} (Avg: {avg(students[sid]['scores'])})", students))

# ---- Business Rules (if/elif/else with and/or) ----
def eligible_for_scholarship(student_id: str) -> bool:
    if not student_exists(student_id):
        return False
    s = students[student_id]
    average = avg(s["scores"])
    # Example rule: avg >= 90 OR (avg >= 85 AND enrolled in 'DataSci')
    if average >= 90 or (average >= 85 and ("DataSci" in s["courses"])):
        return True
    elif average >= 80 and s["age"] < 21:
        # Young high performers
        return True
    else:
        return False


# ---- Menu / CLI (while, for, break, continue) ----
def menu():
    while True:
        print("\n===== Student System =====")
        print("1) Create Student")
        print("2) Read Student")
        print("3) Update Student")
        print("4) Delete Student")
        print("5) Add Score / Remove Score")
        print("6) Add Course / Remove Course")
        print("7) List All Students")
        print("8) Top Students (Filter)")
        print("9) Scholarship Check")
        print("0) Exit")

        choice = input("Select option: ").strip()

        if choice == "1":
            sid = input("ID: ").strip()
            name = input("Name: ").strip()
            try:
                age = int(input("Age: ").strip())
                row = int(input("Seat Row: ").strip())
                col = int(input("Seat Col: ").strip())
            except ValueError:
                print("[ERR] Age/Seat must be integers.")
                continue  # (demonstrates 'continue')
            create_student(sid, name, age, (row, col))

        elif choice == "2":
            sid = input("ID: ").strip()
            read_student(sid)

        elif choice == "3":
            sid = input("ID: ").strip()
            if not student_exists(sid):
                print("[ERR] Not found.")
                continue
            name = input("New Name (blank=skip): ").strip()
            age_txt = input("New Age (blank=skip): ").strip()
            seat_row = input("New Seat Row (blank=skip): ").strip()
            seat_col = input("New Seat Col (blank=skip): ").strip()
            grad_txt = input("Graduated? (y/n/blank=skip): ").strip().lower()

            age = int(age_txt) if age_txt else None
            seat = (int(seat_row), int(seat_col)) if seat_row and seat_col else None
            if grad_txt == "y":
                graduated = True
            elif grad_txt == "n":
                graduated = False
            else:
                graduated = None

            update_student(sid, name if name else None, age, seat, graduated)

        elif choice == "4":
            sid = input("ID: ").strip()
            delete_student(sid)

        elif choice == "5":
            sid = input("ID: ").strip()
            if not student_exists(sid):
                print("[ERR] Not found.")
                continue
            sub = input("a) Add Score  b) Remove Score: ").strip().lower()
            if sub == "a":
                try:
                    score = float(input("Score (0-100): ").strip())
                except ValueError:
                    print("[ERR] Score must be a number.")
                    continue
                add_score(sid, score)
            elif sub == "b":
                try:
                    idx = int(input("Score index to remove (0-based): ").strip())
                except ValueError:
                    print("[ERR] Index must be an integer.")
                    continue
                remove_score(sid, idx)
            else:
                print("[WARN] Unknown option.")

        elif choice == "6":
            sid = input("ID: ").strip()
            if not student_exists(sid):
                print("[ERR] Not found.")
                continue
            sub = input("a) Add Course  b) Remove Course: ").strip().lower()
            course = input("Course name: ").strip()
            if sub == "a":
                add_course(sid, course)
            elif sub == "b":
                remove_course(sid, course)
            else:
                print("[WARN] Unknown option.")

        elif choice == "7":
            # for-loop with break example (stops if too many)
            count = 0
            for sid in students:
                print(format_student(sid))
                count += 1
                if count >= 50:   # safety stop
                    print("[INFO] Showing first 50 only.")
                    break

            # map/lambda pretty names
            print("Summary:", names_summary())

        elif choice == "8":
            try:
                thr = float(input("Avg threshold (default=85): ").strip() or 85)
            except ValueError:
                thr = 85.0
            ids = top_students(thr)
            if ids:
                print(f"[OK] Top students (avg >= {thr}): {ids}")
            else:
                print("[INFO] No students met the threshold.")

        elif choice == "9":
            sid = input("ID: ").strip()
            print(f"Eligible for scholarship: {eligible_for_scholarship(sid)}")

        elif choice == "0":
            print("Goodbye!")
            break  # (demonstrates 'break' to exit loop)

        else:
            print("[WARN] Invalid choice. Try again.")

# ---- Run the menu if executed as a script ----
if __name__ == "__main__":
    menu()
