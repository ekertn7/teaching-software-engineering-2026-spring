import os
from dataclasses import dataclass


@dataclass
class Person:
    name: str
    age: int


if __name__ == "__main__":
    user = Person("Nikita", 28)
    print(user)
