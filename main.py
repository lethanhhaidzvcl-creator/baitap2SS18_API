from fastapi import (
    FastAPI,
    Depends,
    status
)
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schema import (
    StudentDTO,
    StudentResponse,
    WorkshopDTO,
    WorkshopResponse,
    RegistrationDTO,
    RegistrationResponse,
    StudentWorkshopResponse,
    WorkshopStudentResponse
)
import service


Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentDTO,
    db: Session = Depends(get_db)
):
    return service.create_student(db, student)


@app.get(
    "/students",
    response_model=list[StudentResponse]
)
def get_students(
    db: Session = Depends(get_db)
):
    return service.get_students(db)


@app.post(
    "/workshops",
    response_model=WorkshopResponse,
    status_code=status.HTTP_201_CREATED
)
def create_workshop(
    workshop: WorkshopDTO,
    db: Session = Depends(get_db)
):
    return service.create_workshop(
        db,
        workshop
    )


@app.get(
    "/workshops",
    response_model=list[WorkshopResponse]
)
def get_workshops(
    db: Session = Depends(get_db)
):
    return service.get_workshops(db)


@app.get(
    "/workshops/{workshop_id}",
    response_model=WorkshopResponse
)
def get_workshop(
    workshop_id: int,
    db: Session = Depends(get_db)
):
    return service.get_workshop(
        db,
        workshop_id
    )


@app.post(
    "/registrations",
    response_model=RegistrationResponse,
    status_code=status.HTTP_201_CREATED
)
def create_registration(
    registration: RegistrationDTO,
    db: Session = Depends(get_db)
):
    return service.create_registration(
        db,
        registration
    )


@app.get(
    "/students/{student_id}/workshops",
    response_model=StudentWorkshopResponse
)
def get_student_workshops(
    student_id: int,
    db: Session = Depends(get_db)
):
    return service.get_student_workshops(
        db,
        student_id
    )


@app.get(
    "/workshops/{workshop_id}/students",
    response_model=WorkshopStudentResponse
)
def get_workshop_students(
    workshop_id: int,
    db: Session = Depends(get_db)
):
    return service.get_workshop_students(
        db,
        workshop_id
    )


@app.put(
    "/registrations/{registration_id}",
    response_model=RegistrationResponse
)
def cancel_registration(
    registration_id: int,
    db: Session = Depends(get_db)
):
    return service.cancel_registration(
        db,
        registration_id
    )