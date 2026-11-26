import json

from DataReader import DataReader
from Types import DataType


class JsonDataReader(DataReader):
    def read(self, path: str) -> DataType:
        with open(path, encoding='utf-8-sig') as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError('В JSON ожидается объект со списком студентов')

        students: DataType = {}
        for name, subjects in data.items():
            if not isinstance(subjects, dict):
                raise ValueError(f'Для {name} ожидается объект оценок')
            if any(type(score) is not int for score in subjects.values()):
                raise ValueError(f'Оценки {name} должны быть целыми')
            students[name] = list(subjects.items())
        return students
