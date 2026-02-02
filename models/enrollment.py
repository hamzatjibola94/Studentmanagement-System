from __future__ import annotations
from datetime import date


class Enrollment:
    def __init__(self, student_id: str, course_code: str, enrolled_on: str | None = None, grade: str | None = None):
        self.student_id = student_id
        self.course_code = course_code
        self.enrolled_on = enrolled_on or date.today().isoformat()
        self.grade = grade  # can be None until assigned

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "course_code": self.course_code,
            "enrolled_on": self.enrolled_on,
            "grade": self.grade,
        }

    @staticmethod
    def from_dict(d: dict) -> "Enrollment":
        return Enrollment(
            student_id=d["student_id"],
            course_code=d["course_code"],
            enrolled_on=d.get("enrolled_on"),
            grade=d.get("grade"),
        )

    def __str__(self) -> str:
        g = self.grade if self.grade is not None else "N/A"
        return f"{self.student_id} -> {self.course_code} | Enrolled: {self.enrolled_on} | Grade: {g}"
