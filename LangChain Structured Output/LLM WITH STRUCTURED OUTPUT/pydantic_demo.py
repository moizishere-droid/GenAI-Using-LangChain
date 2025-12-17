from pydantic import BaseModel , EmailStr , Field
from typing import Optional

class Student(BaseModel):
    name: str = "Moiz" # default value
    age : Optional[int] = None # Optinal values --> can be or cannot be there
    email : EmailStr = "abdulmoiz@gamil.com"
    cgpa : float = Field(ge=0.0 , lt=4.0 , default=2 , description="cgpa of students") # ge = greater than equal to , le = less than equal to

#new_student = {"age":"24"} # pydantic smart enough to convert string to int if string contain number
#new_student = {"email":"abdulmoiz@gamil.com"} # validate email format
new_student = {"cgpa":1} # You can apply range validation on numeric values

student = Student(**new_student)
print(student)



# DICTONARY REPRESENTATION
student_dict = dict(student)
print(student_dict["age"])

# JSON REPRESENTATION
student_json = student.model_dump_json()
print(student_json)