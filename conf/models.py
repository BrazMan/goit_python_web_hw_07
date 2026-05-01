from tkinter.constants import CASCADE

from sqlalchemy import Column, Integer, String, ForeignKey, create_engine, join, CheckConstraint, DateTime
from sqlalchemy.orm import sessionmaker, relationship, declarative_base

Base = declarative_base()


class Teacher(Base):
    __tablename__ = 'teacher'
    id = Column(Integer, primary_key=True)
    name = Column('name', String(150), nullable=False)


class Student(Base):
    __tablename__ = 'student'
    id = Column(Integer, primary_key=True)
    name = Column('name', String(150), nullable=False)
    group_id = Column(Integer, ForeignKey('group.id', ondelete='CASCADE', onupdate='CASCADE'))
    group = relationship('Group', backref='student')


class Group(Base):
    __tablename__ = 'group'
    id = Column(Integer, primary_key=True)
    name = Column('name', String(150), nullable=False)


class Subject(Base):
    __tablename__ = 'subject'
    id = Column(Integer, primary_key=True)
    name = Column('name', String(175), nullable=False)
    teacher_id = Column(Integer, ForeignKey('teacher.id', ondelete='CASCADE', onupdate='CASCADE'))
    teacher = relationship('Teacher', backref='subject')


class Grade(Base):
    __tablename__ = 'grades'
    id = Column(Integer, primary_key=True)
    value = Column('grade', Integer, nullable=False)
    subject_id = Column(Integer, ForeignKey('subject.id', ondelete='CASCADE', onupdate='CASCADE'))
    student_id = Column(Integer, ForeignKey('student.id', ondelete='CASCADE', onupdate='CASCADE'))
    date = Column('date', DateTime, nullable=False)
    subject = relationship('Subject', backref='grades')
    student = relationship('Student', backref='grades')


model_map = {
    'student': Student,
    'teacher': Teacher,
    'subject': Subject,
    'grade': Grade,
    'group': Group, }
