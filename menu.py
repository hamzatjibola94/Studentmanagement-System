from __future__ import annotations

from models.student import Student
from models.course import Course


class Menu:
    """
    Dynamic menu requirement
    """

    def __init__(self, manager):
        self.manager = manager
        self.running = True

    def run(self) -> None:
        while self.running:
            self.show_main_menu()
            choice = input("Select option: ").strip()
            if choice == "1":
                self.student_menu()
            elif choice == "2":
                self.course_menu()
            elif choice == "3":
                self.enrollment_menu()
            elif choice == "4":
                self.reports_menu()
            elif choice == "0":
                self.running = False
            else:
                print("Invalid option. Try again.")

    def show_main_menu(self) -> None:
        print("\n STUDENT MANAGEMENT SYSTEM ")
        print("1) Students")
        print("2) Courses")
        print("3) Enrollments")
        print("4) Reports")
        print("0) Exit")

    #  Students 
    def student_menu(self) -> None:
        while True:
            print("\nStudent Menu ")
            print("1) Add student")
            print("2) List students")
            print("3) Remove student")
            print("0) Back")

            c = input("Select option: ").strip()
            try:
                if c == "1":
                    sid = input("Student ID: ").strip()
                    name = input("Full name: ").strip()
                    age = int(input("Age: ").strip())
                    email = input("Email: ").strip()
                    self.manager.add_student(Student(sid, name, age, email))
                    self.manager.save()
                    print("Student added.")
                elif c == "2":
                    items = self.manager.list_students()
                    if not items:
                        print("No students found.")
                    else:
                        for i in items:
                            print(" -", i)
                elif c == "3":
                    sid = input("Student ID to remove: ").strip()
                    self.manager.remove_student(sid)
                    self.manager.save()
                    print("Student removed.")
                elif c == "0":
                    return
                else:
                    print("Invalid option.")
            except Exception as e:
                print("Error:", e)

    # Courses 
    def course_menu(self) -> None:
        while True:
            print("\n Course Menu ")
            print("1) Add course")
            print("2) List courses")
            print("3) Remove course")
            print("0) Back")

            c = input("Select option: ").strip()
            try:
                if c == "1":
                    code = input("Course code (e.g., CS101): ").strip().upper()
                    title = input("Course title: ").strip()
                    credits = int(input("Credits: ").strip())
                    self.manager.add_course(Course(code, title, credits))
                    self.manager.save()
                    print("Course added.")
                elif c == "2":
                    items = self.manager.list_courses()
                    if not items:
                        print("No courses found.")
                    else:
                        for i in items:
                            print(" -", i)
                elif c == "3":
                    code = input("Course code to remove: ").strip().upper()
                    self.manager.remove_course(code)
                    self.manager.save()
                    print("Course removed.")
                elif c == "0":
                    return
                else:
                    print("Invalid option.")
            except Exception as e:
                print("Error:", e)

    # Enrollments 
    def enrollment_menu(self) -> None:
        while True:
            print("\n Enrollment Menu ")
            print("1) Enroll student in course")
            print("2) List all enrollments")
            print("3) List a student's enrollments")
            print("4) Assign grade")
            print("0) Back")

            c = input("Select option: ").strip()
            try:
                if c == "1":
                    sid = input("Student ID: ").strip()
                    code = input("Course code: ").strip().upper()
                    self.manager.enroll_student(sid, code)
                    self.manager.save()
                    print("Enrollment created.")
                elif c == "2":
                    items = self.manager.list_enrollments()
                    if not items:
                        print("No enrollments found.")
                    else:
                        for i in items:
                            print(" -", i)
                elif c == "3":
                    sid = input("Student ID: ").strip()
                    items = self.manager.list_enrollments_for_student(sid)
                    if not items:
                        print("No enrollments for this student.")
                    else:
                        for i in items:
                            print(" -", i)
                elif c == "4":
                    sid = input("Student ID: ").strip()
                    code = input("Course code: ").strip().upper()
                    grade = input("Grade (e.g., A, B+, PASS): ").strip()
                    self.manager.assign_grade(sid, code, grade)
                    self.manager.save()
                    print("Grade assigned.")
                elif c == "0":
                    return
                else:
                    print("Invalid option.")
            except Exception as e:
                print("Error:", e)

    # Reports 
    def reports_menu(self) -> None:
        while True:
            print("\n Reports Menu ")
            print("1) Quick summary counts")
            print("0) Back")

            c = input("Select option: ").strip()
            if c == "1":
                print(f"Students: {len(self.manager.students)}")
                print(f"Courses: {len(self.manager.courses)}")
                print(f"Enrollments: {len(self.manager.enrollments)}")
            elif c == "0":
                return
            else:
                print("Invalid option.")
