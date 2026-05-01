from sqlalchemy import func, desc

from conf.models import Teacher, Subject, Student, Group, Grade
from conf.db import session


def select_01():
    result = session.query(Student.id, Student.name, func.round(func.avg(Grade.value), 2).label('avg_grade')) \
        .select_from(Student).join(Grade).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()
    return result


def select_02():
    result = session.query(Student.id, Student.name, func.round(func.avg(Grade.value), 2).label('avg_grade')) \
        .select_from(Student).join(Grade).filter(Grade.subject_id == 2).group_by(Student.id).order_by(
        desc('avg_grade')).limit(1).all()
    return result


def select_03():
    """SELECT
    sg.name AS group_name,
    s.name AS subject_name,
    ROUND(AVG(g.value), 2) AS avg_grade
FROM grade g
JOIN students st ON g.student_id = st.id
JOIN stud_group sg ON st.group_id = sg.id
JOIN subject s ON g.subject_id = s.id
WHERE s.id = 1
GROUP BY sg.name, s.name
ORDER BY avg_grade DESC;"""
    result = session.query(Group.name, Subject.name,
                           func.round(func.avg(Grade.value), 2).label('avg_grade')).select_from(Grade).join(
        Student).join(Group).join(Subject).filter(
        Grade.subject_id == 1).group_by(Group.name, Subject.name).order_by(desc('avg_grade')).all()
    return result


def select_04():
    """SELECT ROUND(AVG(value), 2) AS avg_grade
FROM grade;"""
    result = session.query(func.round(func.avg(Grade.value), 2).label('avg_grade')).all()
    return result


def select_05():
    """select
	s.name as subject_name,
	t.name as teacher_name
from subject s
join teacher t on s.teacher_id = t.id
where t.id = 3;"""
    result = session.query(Subject.name, Teacher.name).select_from(Subject).join(Teacher).filter(Teacher.id == 1).all()
    return result


def select_06():
    """"select
	st.name as student_name
from stud_group sg
join students st on st.group_id = sg.id
where sg.id = 2;"""
    result = session.query(Student.name).select_from(Group).join(Student).filter(Group.id == 1).all()
    return result


def select_07():
    """select
	g.value as grade,
	st.name as student,
	sg.name as group_name,
	s.name as subject
from grade g
join students st on st.id = g.student_id
join stud_group sg on sg.id = st.group_id
join subject s on s.id = g.subject_id
where s.id = 1 and sg.id = 1;
"""
    result = session.query(Grade.value, Student.name, Group.name, Subject.name).select_from(Grade).join(Student).join(Group).join(Subject).filter(Student.id == 1, Group.id == 2).all()
    return result

def select_08():
    """select
	t.name as teacher,
	round(avg(g.value), 2) as avg_grade
from teacher t
left join subject s on s.teacher_id = t.id
left join grade g on g.subject_id = s.id
where t.id = 3
group by t.name;"""
    result = session.query(Teacher.name, func.round(func.avg(Grade.value), 2)).select_from(Teacher).join(Subject).join(Grade).filter(Teacher.id == 1).group_by(Teacher.name).all()
    return result

def select_09():
    """select distinct
	st.name as student,
	s.name as subject
from students st
join grade g on g.student_id = st.id
join subject s on s.id = g.subject_id
where st.id = 4;"""
    result = session.query(Student.name, Subject.name).select_from(Student).join(Grade).join(Subject).filter(Student.id == 4).distinct().all()
    return result

def select_10():
    """select distinct
	st.name as student,
	t.name as teacher,
	s.name as subject
from grade g
join students st on g.student_id = st.id
join subject s on g.subject_id = s.id
join teacher t on s.teacher_id = t.id
where st.id = 2 and t.id = 3;"""
    result = session.query(Student.name, Teacher.name, Subject.name).select_from(Grade).join(Student).join(Subject).join(Teacher).filter(Student.id == 2, Teacher.id == 1).distinct().all()
    return result


# if __name__ == '__main__':
#     print(select_01())
#     print(select_02())
#     print(select_03())
#     print(select_04())
#     print(select_05())
#     print(select_06())
#     print(select_07())
#     print(select_08())
#     print(select_09())
#     print(select_10())
