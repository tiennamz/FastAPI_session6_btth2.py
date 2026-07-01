from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class CreateStudent(BaseModel):
    code: str
    name: str
    email: str
    age: int = Field(gt=0)

@app.post('/students')
def create_student(new_student: CreateStudent):
    students.append({'id': max([s.get('id') for s in students], default=0) + 1, **new_student.dict()})
    raise HTTPException(
        status_code=201,
        detail='Thêm học viên thành công'
    )
    
@app.get('/students/{student_id}')
def find_student_by_id(student_id: int):
    return next((s for s in students if s.get('id') == student_id), None)

@app.put('/students/{student_id}')
def update_student(student_id: int, update_student: CreateStudent):
    for student in students:
        if student.get('id') == student_id:
            student.update(update_student.dict())
            return {
                'message': 'Cập nhật thành công'
            }
            
    return {
        'message': 'Không tìm thấy học viên'
    }

@app.delete('/students/{student_id}')
def delete_student(student_id: int):
    for student in students:
        if student.get('id') == student_id:
            students.remove(student)
            return {
                'message': 'Xóa thành công'
            }
    return {
        'message': 'Không tìm thấy học viên'
    }
    
@app.get("/students")
def get_students(
    keyword: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None
):
    filtered_students = students

    if keyword:
        keyword_lower = keyword.lower()
        filtered_students = [
            student for student in filtered_students 
            if keyword_lower in student["name"].lower() or keyword_lower in student["code"].lower() or keyword_lower in student["email"].lower()
        ]

    if min_age:
        filtered_students = [student for student in filtered_students if student["age"] >= min_age]

    if max_age:
        filtered_students = [student for student in filtered_students if student["age"] <= max_age]

    return filtered_students