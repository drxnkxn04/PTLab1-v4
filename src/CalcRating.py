from Types import DataType

RatingType = dict[str, float]


class CalcRating:
    def __init__(self, data: DataType) -> None:
        self.data: DataType = data
        self.rating: RatingType = {}

    def calc(self) -> RatingType:
        self.rating.clear()
        for name, subjects in self.data.items():
            if subjects:
                self.rating[name] = sum(
                    score for _, score in subjects
                ) / len(subjects)
        return self.rating
