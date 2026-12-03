from datetime import datetime, timedelta
from array import array

SETTINGS = ("PASS_MARK", 60)

scores = array('i')

def validate_mark(mark):
    try:
        mark = int(mark)

        if 0 <= mark <= 100:
            return mark

        return None

    except ValueError:
        return None


def calculate_result(mark, learner_type):
    status = "PASS" if mark >= 60 else "AT RISK"

    if learner_type.lower() == "funded":
        fee = 250.00
    else:
        fee = 500.00

    return status, fee


def follow_up_date(registration_date):
    date_obj = datetime.strptime(
        registration_date,
        "YYYY-MM-DD"
    ).date()

    return date_obj + timedelta(days=14)

    class Learner:

    def __init__(self, learner_id,
                 name,
                 programme,
                 mark,
                 learner_type,
                 reg_date):

        self.learner_id = learner_id
        self.name = name
        self.programme = programme
        self.quiz_mark = mark
        self.learner_type = learner_type
        self.reg_date = reg_date

    property
    def quiz_mark(self):
        return self._quiz_mark

    quiz_mark.setter
    def quiz_mark(self, value):

        if not 0 <= int(value) <= 100:
            raise ValueError("Mark must be 0-100")

        self._quiz_mark = int(value)

    def calculate_fee(self):
        return 500.00


class FundedLearner(Learner):

    def calculate_fee(self):
        return 250.00