from __future__ import annotations
from dataclasses import dataclass
from models.person import Person


class Student(Person):
    """
    Inheritance:
      - Student inherits from Person.

    Polymorphism:
      - Overrides display_info() from Person.
    """

    def __init__(self, student_id: str, full_name: str, age: int, email: str):
        super().__init__(student_id, full_name)
        self.__age = None
        self.__email = None
        self.age = age
        self.email = email

    @property
    def age(self) -> int:
        return self.__age

    @age.setter
    def age(self, value: int) -> None:
        if not isinstance(value, int):
            raise ValueError("Age must be an integer.")
        if value < 5 or value > 120:
            raise ValueError("Age must be between 5 and 120.")
        self.__age = value

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, value: str) -> None:
        value = (value or "").strip()
        if "@" not in value or "." not in value:
            raise ValueError("Email looks invalid.")
        self.__email = value

    def display_info(self) -> str:
        # Polymorphism: same method name, different implementation than Person
        return f"Student[{self.person_id}] {self.full_name} | Age: {self.age} | Email: {self.email}"

    def to_dict(self) -> dict:
        return {
            "student_id": self.person_id,
            "full_name": self.full_name,
            "age": self.age,
            "email": self.email,
        }

    @staticmethod
    def from_dict(d: dict) -> "Student":
        return Student(
            student_id=d["student_id"],
            full_name=d["full_name"],
            age=int(d["age"]),
            email=d["email"],
        )
