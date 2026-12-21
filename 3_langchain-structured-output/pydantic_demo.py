from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):

    name:str = 'blahblah'
    age: Optional[int] = None

# new_student = {'name': 'blahblah'}
new_student = {'age': 32}

Student = Student(**new_student)

print(Student)