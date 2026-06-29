from fastapi import FastAPI, HTTPException

app = FastAPI()

# Dữ liệu mẫu (yêu cầu ít nhất 3 khóa học)
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "level": "beginner", "price": 1500000},
    {"id": 2, "code": "FA101", "name": "FastAPI Basic", "level": "beginner", "price": 2000000},
    {"id": 3, "code": "DS101", "name": "Data Science", "level": "advanced", "price": 3000000}
]

# API 1: Kiểm tra hệ thống
@app.get("/health")
def check_health():
    return {"message": "API is running"}

# API 2: Lấy danh sách khóa học
@app.get("/courses")
def get_courses():
    return courses

# API 3: Xem chi tiết khóa học
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    # Kiểm tra ID không hợp lệ
    if course_id <= 0:
        raise HTTPException(status_code=400, detail="ID phải là số nguyên dương")
    
    # Tìm kiếm khóa học
    for course in courses:
        if course["id"] == course_id:
            return course
            
    # Nếu không tìm thấy
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")