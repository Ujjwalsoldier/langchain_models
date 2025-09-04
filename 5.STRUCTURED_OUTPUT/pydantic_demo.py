from pydantic import BaseModel , EmailStr , Field
from typing import Optional


# Basic example
class Student(BaseModel):

    name : str 

new_student = {'name' : 'Ujjwal'}

student=Student(**new_student)

print(type(student))




# Default Values
class Student(BaseModel):

    name : str = 'Ujjwal'

new_student1 = {}

student=Student(**new_student1)

print(student.name)




# Optional Field

class Student(BaseModel):

    name : str = 'Ujjwal'
    age : Optional[int] = None 

new_student2 = {'age':32}

student=Student(**new_student2)

print(student)
print(student.name)
print(student.age)

# Coerce typing
class Student(BaseModel):

    name : str = 'Ujjwal'
    age : Optional[int] = None 

new_student2 = {'age':'32'}

student=Student(**new_student2)

print(student)

# Builtin  validation

class Student(BaseModel):

    name : str = 'Ujjwal'
    age : Optional[int] = None
    email : EmailStr 

new_student3 = {'age':32 ,'email': 'abc@gmail.com' }

student=Student(**new_student3)

print(student)


#Field 

class Student(BaseModel):

    name : str = 'Ujjwal'
    age : Optional[int] = None
    email : EmailStr 
    cgpa : float = Field(gr = 0 , lt = 10 , default = 5)

new_student3 = {'age':32 ,'email': 'abc@gmail.com' , 'cgpa' : 5 }

student=Student(**new_student3)

print(student)





