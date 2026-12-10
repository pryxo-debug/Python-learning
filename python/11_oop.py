"""Module 11: classes, objects, inheritance and composition."""
from dataclasses import dataclass

@dataclass
class Course:
    title: str
    duration_weeks: int

    def summary(self) -> str:
        return f"{self.title}: {self.duration_weeks} weeks"

class OnlineCourse(Course):
    platform: str = "Web"

if __name__ == "__main__":
    course = Course("Python Foundations", 4)
    print(course.summary())
