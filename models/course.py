from __future__ import annotations


class Course:
    def __init__(self, course_code: str, title: str, credits: int):
        self.__course_code = (course_code or "").strip().upper()
        self.__title = None
        self.__credits = None

        self.title = title
        self.credits = credits

    @property
    def course_code(self) -> str:
        return self.__course_code

    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, value: str) -> None:
        value = (value or "").strip()
        if len(value) < 2:
            raise ValueError("Course title must be at least 2 characters.")
        self.__title = value

    @property
    def credits(self) -> int:
        return self.__credits

    @credits.setter
    def credits(self, value: int) -> None:
        if not isinstance(value, int):
            raise ValueError("Credits must be an integer.")
        if value < 1 or value > 60:
            raise ValueError("Credits must be between 1 and 60.")
        self.__credits = value

    def to_dict(self) -> dict:
        return {
            "course_code": self.course_code,
            "title": self.title,
            "credits": self.credits
        }

    @staticmethod
    def from_dict(d: dict) -> "Course":
        return Course(
            course_code=d["course_code"],
            title=d["title"],
            credits=int(d["credits"]),
        )

    def __str__(self) -> str:
        return f"{self.course_code} - {self.title} ({self.credits} credits)"
