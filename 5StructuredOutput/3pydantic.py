from pydantic import BaseModel, EmailStr, Field
from typing import Optional
import os

os.system("cls")


class Student(BaseModel):
    name: str = "Deep"
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(
        gt=0,
        lt=10,
        default=8,
        description="decimal value representing the cgpa of the student",
    )


new_student = {"age": "32", "email": "deep@24gmail.com", "cgpa": 9}

student = Student(**new_student)

stu_dict = student.model_dump()
# print(stu_dict["age"])

stu_json = student.model_dump_json()
print(stu_json)
