from __future__ import annotations
from abc import ABC, abstractmethod


class Person(ABC):
    """
    Abstraction:
      - Person is an abstract base class (ABC).
      - You cannot create Person directly; only subclasses implement required behavior.
    """

    def __init__(self, person_id: str, full_name: str):
        self._person_id = person_id          # protected (by convention)
        self.__full_name = full_name         # Encapsulation: private attribute

    # Encapsulation: getter/setter with simple validation
    @property
    def full_name(self) -> str:
        return self.__full_name

    @full_name.setter
    def full_name(self, value: str) -> None:
        value = (value or "").strip()
        if len(value) < 2:
            raise ValueError("Full name must be at least 2 characters.")
        self.__full_name = value

    @property
    def person_id(self) -> str:
        return self._person_id

    @abstractmethod
    def display_info(self) -> str:
        """
        Polymorphism:
          - Subclasses must implement this method.
        """
        raise NotImplementedError
