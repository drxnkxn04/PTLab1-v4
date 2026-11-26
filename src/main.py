import argparse
import sys
from pathlib import Path

from CalcAcademicDebts import CalcAcademicDebts
from CalcRating import CalcRating
from JsonDataReader import JsonDataReader
from TextDataReader import TextDataReader


def get_path_from_arguments(args) -> str:
    parser = argparse.ArgumentParser(description="Path to datafile")
    parser.add_argument("-p", dest="path", type=str,
                        required=True, help="Path to datafile")
    args = parser.parse_args(args)
    return args.path


def main() -> None:
    path = get_path_from_arguments(sys.argv[1:])
    if Path(path).suffix.lower() == '.json':
        reader = JsonDataReader()
    else:
        reader = TextDataReader()

    try:
        students = reader.read(path)
    except (OSError, ValueError) as error:
        raise SystemExit(f'Ошибка чтения данных: {error}') from error

    print("Students: ", students)
    rating = CalcRating(students).calc()
    print("Rating: ", rating)
    debt_count = CalcAcademicDebts(students).calc()
    print('Количество студентов с академическими задолженностями:',
          debt_count)


if __name__ == "__main__":
    main()
