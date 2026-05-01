import argparse
from conf.db import session
from conf import models
from sqlalchemy.sql import select
from datetime import datetime


def get_model(model_name: str):
    try:
        return getattr(models, model_name.capitalize())
    except AttributeError:
        raise ValueError(f"Модель '{model_name}' не знайдено")


def extract_data(args):
    data = vars(args)

    data.pop("model", None)
    data.pop("action", None)
    data.pop("id", None)

    return {k: v for k, v in data.items() if v is not None}


# Get all information selected by model_name
def get_all(model_name: str):
    model = get_model(model_name)
    result = session.execute(select(model.__table__.columns))
    for row in result:
        print(row)


# Create new data for model_name
def create(model_name: str, data):
    model = get_model(model_name)
    data = extract_data(data)
    obj = model(**data)
    if model_name == 'grade' or model_name == 'Grade':
        if obj.date is None:
            obj.date = datetime.now()

    session.add(obj)
    session.commit()
    print(f"Created with id: {obj.id}")


def update(model_name: str, obj_id, data):
    model = get_model(model_name)
    data = extract_data(data)

    obj = session.get(model, obj_id)
    if not obj:
        print("There is no such object")
        return

    if model_name == 'grade' or model_name == 'Grade':
        if obj.date is None:
            obj.date = datetime.now()

    for key, value in data.items():
        setattr(obj, key, value)

    session.add(obj)
    session.commit()
    print(f"Updated {obj.id}")


def delete(model_name: str, obj_id):
    model = get_model(model_name)
    obj = session.get(model, obj_id)
    if not obj:
        print("There is no such object")
        return

    session.delete(obj)
    session.commit()
    print(f"Deleted")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-m", "--model", type=str, required=True)
    parser.add_argument("-a", "--action", type=str, required=True, help="create | list | update | delete")
    # Загальні
    parser.add_argument("--id", type=int)
    parser.add_argument("--name", "-n", type=str)
    # Для Student
    parser.add_argument("--group_id", "--gid", type=int)
    # Для Subject
    parser.add_argument("--teacher_id", "--tid", type=int)
    # Для Grade
    parser.add_argument("--student_id", "--sid", type=int)
    parser.add_argument("--subject_id", "--suid", type=int)
    parser.add_argument("--value", type=int)
    parser.add_argument("--date", type=lambda d: datetime.fromisoformat(d))

    args = parser.parse_args()

    if args.action == "create":
        create(args.model, args)

    elif args.action == "list":
        get_all(args.model)

    elif args.action == "update":
        update(args.model, args.id, args)

    elif args.action == "delete":
        delete(args.model, args.id)


if __name__ == "__main__":
    main()
