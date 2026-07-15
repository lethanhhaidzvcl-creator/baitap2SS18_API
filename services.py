from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Student, Workshop, Registration
from schemas import (
    StudentCreate,
    WorkshopCreate,
    RegistrationCreate
)


def create_student(
    db: Session,
    student_data: StudentCreate
):
    student_code_exists = (
        db.query(Student)
        .filter(
            Student.student_code
            == student_data.student_code
        )
        .first()
    )

    if student_code_exists:
        raise HTTPException(
            status_code=400,
            detail="Mã sinh viên đã tồn tại"
        )

    email_exists = (
        db.query(Student)
        .filter(Student.email == student_data.email)
        .first()
    )

    if email_exists:
        raise HTTPException(
            status_code=400,
            detail="Email đã tồn tại"
        )

    new_student = Student(
        **student_data.model_dump()
    )

    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Không thể tạo sinh viên"
        )


def get_students(db: Session):
    return db.query(Student).all()


def create_workshop(
    db: Session,
    workshop_data: WorkshopCreate
):
    new_workshop = Workshop(
        **workshop_data.model_dump()
    )

    try:
        db.add(new_workshop)
        db.commit()
        db.refresh(new_workshop)

        return new_workshop

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Không thể tạo workshop"
        )


def get_workshops(db: Session):
    return db.query(Workshop).all()


def get_workshop(
    db: Session,
    workshop_id: int
):
    workshop = (
        db.query(Workshop)
        .filter(Workshop.id == workshop_id)
        .first()
    )

    if workshop is None:
        raise HTTPException(
            status_code=404,
            detail="Workshop không tồn tại"
        )

    return workshop


def create_registration(
    db: Session,
    registration_data: RegistrationCreate
):
    student = (
        db.query(Student)
        .filter(
            Student.id == registration_data.student_id
        )
        .first()
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Sinh viên không tồn tại"
        )

    workshop = (
        db.query(Workshop)
        .filter(
            Workshop.id
            == registration_data.workshop_id
        )
        .first()
    )

    if workshop is None:
        raise HTTPException(
            status_code=404,
            detail="Workshop không tồn tại"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Sinh viên không còn hoạt động"
        )

    if workshop.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Workshop không mở đăng ký"
        )

    if datetime.now() >= workshop.start_time:
        raise HTTPException(
            status_code=400,
            detail="Workshop đã bắt đầu"
        )

    registration_exists = (
        db.query(Registration)
        .filter(
            Registration.student_id
            == registration_data.student_id,
            Registration.workshop_id
            == registration_data.workshop_id,
            Registration.status == "ACTIVE"
        )
        .first()
    )

    if registration_exists:
        raise HTTPException(
            status_code=400,
            detail="Sinh viên đã đăng ký workshop"
        )

    participant_count = (
        db.query(Registration)
        .filter(
            Registration.workshop_id
            == registration_data.workshop_id,
            Registration.status == "ACTIVE"
        )
        .count()
    )

    if (
        participant_count
        >= workshop.maximum_participants
    ):
        raise HTTPException(
            status_code=400,
            detail="Workshop đã đủ số lượng"
        )

    old_registration = (
        db.query(Registration)
        .filter(
            Registration.student_id
            == registration_data.student_id,
            Registration.workshop_id
            == registration_data.workshop_id,
            Registration.status == "CANCELLED"
        )
        .first()
    )

    try:
        if old_registration:
            old_registration.status = "ACTIVE"
            old_registration.registered_at = datetime.now()

            db.commit()
            db.refresh(old_registration)

            return old_registration

        new_registration = Registration(
            student_id=registration_data.student_id,
            workshop_id=registration_data.workshop_id
        )

        db.add(new_registration)
        db.commit()
        db.refresh(new_registration)

        return new_registration

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Không thể đăng ký workshop"
        )


def get_student_workshops(
    db: Session,
    student_id: int
):
    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Sinh viên không tồn tại"
        )

    workshops = [
        registration.workshop
        for registration in student.registrations
        if registration.status == "ACTIVE"
    ]

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "workshops": workshops
    }


def get_workshop_students(
    db: Session,
    workshop_id: int
):
    workshop = get_workshop(
        db,
        workshop_id
    )

    students = [
        registration.student
        for registration in workshop.registrations
        if registration.status == "ACTIVE"
    ]

    return {
        "workshop_id": workshop.id,
        "title": workshop.title,
        "students": students
    }


def cancel_registration(
    db: Session,
    registration_id: int
):
    registration = (
        db.query(Registration)
        .filter(Registration.id == registration_id)
        .first()
    )

    if registration is None:
        raise HTTPException(
            status_code=404,
            detail="Đăng ký không tồn tại"
        )

    if registration.status == "CANCELLED":
        raise HTTPException(
            status_code=400,
            detail="Đăng ký đã được hủy trước đó"
        )

    try:
        registration.status = "CANCELLED"

        db.commit()
        db.refresh(registration)

        return registration

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Không thể hủy đăng ký"
        )