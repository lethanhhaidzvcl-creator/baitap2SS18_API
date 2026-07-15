from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    student_code: str = Field(min_length=1, max_length=50)
    full_name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=1, max_length=100)
    status: str = "ACTIVE"


class StudentResponse(StudentCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class WorkshopCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str | None = None
    maximum_participants: int = Field(gt=0)
    status: str = "OPEN"
    start_time: datetime


class WorkshopResponse(WorkshopCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int


class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)


class WorkshopSimple(BaseModel):
    id: int
    title: str
    start_time: datetime

    model_config = ConfigDict(from_attributes=True)


class StudentSimple(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class StudentWorkshopsResponse(BaseModel):
    student_id: int
    full_name: str
    workshops: list[WorkshopSimple]


class WorkshopStudentsResponse(BaseModel):
    workshop_id: int
    title: str
    students: list[StudentSimple]