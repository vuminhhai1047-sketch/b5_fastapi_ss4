from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()


class CreateStudent(BaseModel):
    full_name: str = Field(
        min_length=3,
        pattern=r"^[a-zA-ZÀ-ỹ]+(\s[a-zA-ZÀ-ỹ]+)*$"
    )
    email: EmailStr
    age: int = Field(ge=15, le=60)
    phone: str = Field(
        min_length=10,
        max_length=11,
        pattern=r"^(03|05|07|08|09)\d{8}$"
    )
    course: str
    note: str | None = Field(default=None, max_length=200)


@app.post("/students/register")
def create_student(student: CreateStudent):
    return {
        "message": "Đăng ký học viên thành công",
        "data": student
    }