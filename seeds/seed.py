import random

from faker import Faker
from sqlalchemy.exc import SQLAlchemyError

from conf.db import session
from conf.models import Teacher, Subject, Student, Group, Grade

fake = Faker('uk-UA')

students = []


def insert_students():
    for _ in range(40):
        student = Student(
            name=fake.name(),
            group=random.choice(groups)
        )
        session.add(student)
        students.append(student)


teachers = []


def insert_teachers():
    for _ in range(5):
        teacher = Teacher(
            name=fake.name()
        )
        session.add(teacher)
        teachers.append(teacher)


subjects = []


def insert_subjects():
    for _ in range(7):
        subject = Subject(
            name=fake.language_name(),
            teacher=random.choice(teachers)
        )
        session.add(subject)
        subjects.append(subject)


groups = []


def insert_groups():
    for _ in range(3):
        group = Group(
            name=fake.word()
        )
        session.add(group)
        groups.append(group)


session.commit()


def insert_grade():
    for student in students:
        grades = []
        for subject in subjects:
            grades.append(Grade(
                value=random.randint(1, 100),
                subject=subject,
                student=student,
                date=fake.date_between(start_date='-1y', end_date='today')
            ))

        remaining = 20 - len(subjects)
        for _ in range(remaining):
            grades.append(Grade(
                value=random.randint(1, 100),
                subject=random.choice(subjects),
                student=student,
                date=fake.date_between(start_date='-1y', end_date='today')
            ))
        session.add_all(grades)

if __name__ == '__main__':
    try:
        insert_groups()
        insert_teachers()
        insert_subjects()
        insert_students()
        session.flush()
        insert_grade()
        session.commit()
    except SQLAlchemyError as e:
        print(e)
        session.rollback()
    finally:
        session.close()
