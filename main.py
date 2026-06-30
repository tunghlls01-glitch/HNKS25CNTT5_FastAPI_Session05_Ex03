"""
phân tích:
Input API nhận là: student_id int, course_id: int
Output thành công: 
- trả thông báo thành công và hiển thị data
Output thất bại trả về lỗi 400
Giải pháp:
- tạo fastapi và dữ liệu
- tạo pydantic để lấy  BaseModel, Field
- tạo class con kế thừa BaseModel
- dùng post để thêm 
- tạo hàm nhận class con
- bên trong hàm sử lý như sau:
    student_id phải tồn tại.
    course_id phải tồn tại.
    Một học viên không được đăng ký trùng cùng một khóa học.
    Nếu khóa học đã đủ sĩ số thì không cho đăng ký thêm.
    Nếu tạo thành công, trả về status code 201 Created.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()
students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]
class registration(BaseModel):
    student_id: int = Field(...)
    course_id: int = Field(...)
@app.post("/registrations",status_code=201)
def create_registrations(registration: registration):
    flag_std = False
    for value in students:
        if value["id"] == registration.student_id:
            flag_std = True
            break
    if not flag_std:
        raise HTTPException(
            status_code=404,
            detail="Student không tồn tại"
        )
    flag_c = False
    course = None
    for value in courses:
        if value["id"] == registration.course_id:
            flag_c = True
            course = value
            break
    if not flag_c:
        raise HTTPException(
            status_code=404,
            detail="Course không tồn tại"
        )
    for value in registrations:
        if value["student_id"] == registration.student_id and value["course_id"] == registration.course_id:
            raise HTTPException(
                status_code=400,
                detail="Student already registered this course"
            )
    count = 0
    for value in registrations:
        if value["course_id"] == registration.course_id:
            count += 1
    if count >= course["capacity"]:
        raise HTTPException(
            status_code=400,
            detail="Course is full"
        )
    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }
    registrations.append(new_registration)
    return {
        "message": "Đăng ký khóa học thành công",
        "data": new_registration
    }

    