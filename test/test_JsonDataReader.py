import json

import pytest

from src.JsonDataReader import JsonDataReader


@pytest.mark.parametrize('encoding', ['utf-8', 'utf-8-sig'])
def test_read_converts_subjects_to_pairs(tmp_path, encoding):
    path = tmp_path / 'students.json'
    data = {'Анна': {'математика': 60, 'химия': 61}, 'Олег': {}}
    path.write_text(json.dumps(data, ensure_ascii=False), encoding=encoding)

    assert JsonDataReader().read(str(path)) == {
        'Анна': [('математика', 60), ('химия', 61)],
        'Олег': [],
    }


def test_read_empty_object_and_reuse_reader(tmp_path):
    path = tmp_path / 'students.json'
    reader = JsonDataReader()
    path.write_text('{"Student": {"Math": 60}}', encoding='utf-8')
    assert reader.read(str(path)) == {'Student': [('Math', 60)]}

    path.write_text('{}', encoding='utf-8')
    assert reader.read(str(path)) == {}


@pytest.mark.parametrize('data', [
    [],
    {'Анна': []},
    {'Анна': {'математика': '60'}},
    {'Анна': {'математика': 60.5}},
    {'Анна': {'математика': False}},
    {'Анна': {'математика': None}},
])
def test_read_rejects_invalid_structure(tmp_path, data):
    path = tmp_path / 'students.json'
    path.write_text(json.dumps(data), encoding='utf-8')

    with pytest.raises(ValueError):
        JsonDataReader().read(str(path))


def test_read_rejects_invalid_json(tmp_path):
    path = tmp_path / 'students.json'
    path.write_text('{', encoding='utf-8')

    with pytest.raises(json.JSONDecodeError):
        JsonDataReader().read(str(path))


def test_read_reports_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        JsonDataReader().read(str(tmp_path / 'missing.json'))
