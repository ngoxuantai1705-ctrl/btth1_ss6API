from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: float

@app.post("/courses")
def add_course(course: Course):
    new_course = course.model_dump()
    new_course["id"] = len(courses) + 1
    courses.append(new_course)
    return new_course

@app.get("/courses")
def get_courses(
    keyword: str = None,
    min_fee: float = None,
    max_fee: float = None
):
    result = courses

    if keyword:
        keyword = keyword.lower()
        result = [
            course for course in result
            if keyword in course["name"].lower()
            or keyword in course["code"].lower()
        ]

    if min_fee is not None:
        result = [
            course for course in result
            if course["fee"] >= min_fee
        ]

    if max_fee is not None:
        result = [
            course for course in result
            if course["fee"] <= max_fee
        ]

    return result

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    raise HTTPException(status_code=404, detail="Course not found")

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    for c in courses:
        if c["id"] == course_id:
            c.update(course.model_dump())
            return c
    raise HTTPException(status_code=404, detail="Course not found")

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for i, course in enumerate(courses):
        if course["id"] == course_id:
            return courses.pop(i)
    raise HTTPException(status_code=404, detail="Course not found")
