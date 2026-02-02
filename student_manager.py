from __future__ import annotations
from typing import Optional, List

from models.student import Student
from models.course import Course
from models.enrollment import Enrollment
from storage import Storage


class StudentManager:
    """
    Core application logic.
    """

    def __init__(self, storage: Storage):
        self.storage = storage
        self.students: list[Student] = []
        self.courses: list[Course] = []
        self.enrollments: list[Enrollment] = []

    # Persistence
    def load(self) -> None:
        data = self.storage.load()
        self.students = [Student.from_dict(s) for s in data.get("students", [])]
        self.courses = [Course.from_dict(c) for c in data.get("courses", [])]
        self.enrollments = [Enrollment.from_dict(e) for e in data.get("enrollments", [])]

    def save(self) -> None:
        data = {
            "students": [s.to_dict() for s in self.students],
            "courses": [c.to_dict() for c in self.courses],
            "enrollments": [e.to_dict() for e in self.enrollments],
        }
        self.storage.save(data)

    # Student
    def add_student(self, student: Student) -> None:
        if self.get_student(student.person_id) is not None:
            raise ValueError("Student ID already exists.")
        self.students.append(student)

    def get_student(self, student_id: str) -> Optional[Student]:
        student_id = (student_id or "").strip()
        for s in self.students:
            if s.person_id == student_id:
                return s
        return None

    def remove_student(self, student_id: str) -> None:
        s = self.get_student(student_id)
        if s is None:
            raise ValueError("Student not found.")
        self.enrollments = [e for e in self.enrollments if e.student_id != student_id]
        self.students.remove(s)

    def list_students(self) -> list[str]:
        return [s.display_info() for s in self.students]

    # Course
    def add_course(self, course: Course) -> None:
        if self.get_course(course.course_code) is not None:
            raise ValueError("Course code already exists.")
        self.courses.append(course)

    def get_course(self, course_code: str) -> Optional[Course]:
        course_code = (course_code or "").strip().upper()
        for c in self.courses:
            if c.course_code == course_code:
                return c
        return None

    def remove_course(self, course_code: str) -> None:
        c = self.get_course(course_code)
        if c is None:
            raise ValueError("Course not found.")
        self.enrollments = [e for e in self.enrollments if e.course_code != c.course_code]
        self.courses.remove(c)

    def list_courses(self) -> list[str]:
        return [str(c) for c in self.courses]

    # Enrollment
    def enroll_student(self, student_id: str, course_code: str) -> None:
        s = self.get_student(student_id)
        if s is None:
            raise ValueError("Student not found.")
        c = self.get_course(course_code)
        if c is None:
            raise ValueError("Course not found.")

        # prevent duplicates
        for e in self.enrollments:
            if e.student_id == s.person_id and e.course_code == c.course_code:
                raise ValueError("Student is already enrolled in this course.")

        self.enrollments.append(Enrollment(student_id=s.person_id, course_code=c.course_code))

    def assign_grade(self, student_id: str, course_code: str, grade: str) -> None:
        student_id = (student_id or "").strip()
        course_code = (course_code or "").strip().upper()
        grade = (grade or "").strip().upper()

        for e in self.enrollments:
            if e.student_id == student_id and e.course_code == course_code:
                e.grade = grade
                return
        raise ValueError("Enrollment not found.")

    def list_enrollments(self) -> list[str]:
        return [str(e) for e in self.enrollments]

    def list_enrollments_for_student(self, student_id: str) -> list[str]:
        student_id = (student_id or "").strip()
        return [str(e) for e in self.enrollments if e.student_id == student_id]
