from Types import DataType

PASSING_SCORE = 61


class CalcAcademicDebts:
    def __init__(self, data: DataType) -> None:
        self.data = data

    def calc(self) -> int:
        return sum(
            any(score <= PASSING_SCORE for _, score in subjects)
            for subjects in self.data.values()
        )
