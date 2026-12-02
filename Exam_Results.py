import math


def _validate_non_empty_str(value, field_name="Значение"):
    if not isinstance(value, str):
        raise TypeError(f"{field_name} должно быть строкой.")
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} не может быть пустым.")
    return cleaned


def _validate_number(
    value,
    *,
    allow_float=True,
    min_value=None,
    strictly_positive=False,
    field_name="Значение",
    max_value=None,
):
    if isinstance(value, bool):
        raise TypeError(f"{field_name} должно быть числом, а не bool.")

    allowed_types = (int, float) if allow_float else int
    if not isinstance(value, allowed_types):
        expected = "числом" if allow_float else "целым числом (int)"
        raise TypeError(f"{field_name} должно быть {expected}.")

    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{field_name} должно быть конечным числом.")

    if strictly_positive and value <= 0:
        raise ValueError(f"{field_name} должно быть больше 0.")

    if min_value is not None and value < min_value:
        raise ValueError(f"{field_name} не может быть меньше {min_value}.")

    if max_value is not None and value > max_value:
        raise ValueError(f"{field_name} не может быть больше {max_value}.")

    return value


class ExamSubject:
    def __init__(self, subject_name, grade):
        self.subject_name = subject_name
        self.grade = grade

    @property
    def subject_name(self):
        return self._subject_name

    @subject_name.setter
    def subject_name(self, value):
        self._subject_name = _validate_non_empty_str(value, "Название предмета")

    @property
    def grade(self):
        return self._grade

    @grade.setter
    def grade(self, value):
        self._grade = _validate_number(
            value,
            allow_float=False,
            min_value=2,
            max_value=5,
            strictly_positive=False,
            field_name="Оценка",
        )

    @staticmethod
    def grade_from_points(points):
        valid_points = _validate_number(
            points,
            allow_float=False,
            min_value=0,
            field_name="Первичные баллы",
        )
        if valid_points < 8:
            return 2
        if valid_points <= 14:
            return 3
        if valid_points <= 21:
            return 4
        return 5

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise TypeError("Данные экзамена должны быть словарём (dict).")
        if "subject_name" not in data or "grade" not in data:
            raise ValueError("Словарь экзамена должен содержать ключи 'subject_name' и 'grade'.")
        return cls(data["subject_name"], data["grade"])

    def __str__(self):
        return f"{self.subject_name}: {self.grade}"


class Student:
    def __init__(self, full_name, class_number, class_name, exams=None):
        self.full_name = full_name
        self.class_number = class_number
        self.class_name = class_name
        self.exams = exams if exams is not None else []

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        self._full_name = _validate_non_empty_str(value, "ФИО студента")

    @property
    def class_number(self):
        return self._class_number

    @class_number.setter
    def class_number(self, value):
        self._class_number = _validate_number(
            value,
            allow_float=False,
            min_value=1,
            field_name="Номер класса",
        )

    @property
    def class_name(self):
        return self._class_name

    @class_name.setter
    def class_name(self, value):
        self._class_name = _validate_non_empty_str(value, "Название класса")

    @property
    def exams(self):
        return self._exams

    @exams.setter
    def exams(self, value):
        if not isinstance(value, list):
            raise TypeError("Экзамены должны быть списком объектов ExamSubject.")
        for exam in value:
            if not isinstance(exam, ExamSubject):
                raise TypeError("Все элементы списка экзаменов должны быть объектами ExamSubject.")
        self._exams = list(value)

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise TypeError("Данные студента должны быть словарём (dict).")
        required_keys = ("full_name", "class_number", "class_name")
        for key in required_keys:
            if key not in data:
                raise ValueError(f"В словаре студента отсутствует обязательный ключ '{key}'.")

        raw_exams = data.get("exams", [])
        if raw_exams is None:
            raw_exams = []
        if not isinstance(raw_exams, list):
            raise TypeError("Поле 'exams' должно быть списком.")

        exams = [
            item if isinstance(item, ExamSubject) else ExamSubject.from_dict(item)
            for item in raw_exams
        ]
        return cls(
            data["full_name"],
            data["class_number"],
            data["class_name"],
            exams=exams,
        )

    def __eq__(self, other):
        if not isinstance(other, Student):
            return False
        return (
            self.full_name.lower() == other.full_name.lower()
            and self.class_number == other.class_number
            and self.class_name.lower() == other.class_name.lower()
        )

    def add_exam(self, exam):
        if not isinstance(exam, ExamSubject):
            raise TypeError("Экзамен должен быть объектом ExamSubject.")
        self._exams.append(exam)


class ExamsReport:
    def __init__(self, students=None):
        self.students = students if students is not None else []

    @property
    def students(self):
        return self._students

    @students.setter
    def students(self, value):
        if not isinstance(value, list):
            raise TypeError("Студенты должны быть списком объектов Student.")
        for student in value:
            if not isinstance(student, Student):
                raise TypeError("Все элементы списка студентов должны быть объектами Student.")
        self._students = list(value)

    def __eq__(self, other):
        if not isinstance(other, ExamsReport):
            return False
        return self.students == other.students

    def add_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Студент должен быть объектом Student.")
        self._students.append(student)

    def average_grade(self):
        if not self.students:
            raise ValueError("Нет студентов для расчета средней оценки.")
        total_grades = 0
        total_exams = 0
        for student in self.students:
            for exam in student.exams:
                total_grades += exam.grade
                total_exams += 1
        if total_exams == 0:
            raise ValueError("Нет экзаменов для расчета средней оценки.")
        return total_grades / total_exams

    def print_report(self):
        if not self.students:
            print("Нет студентов для отчета.")
            return

        print("=== Отчет по результатам ОГЭ ===")
        for student in self.students:
            print(f"\nСтудент: {student.full_name}, Класс: {student.class_number}{student.class_name}")
            if not student.exams:
                print("  Нет экзаменов.")
            else:
                for exam in student.exams:
                    print(f"  {exam}")
                avg_student = sum(exam.grade for exam in student.exams) / len(student.exams)
                print(f"  Средняя оценка: {avg_student:.2f}")

        print("\n--- Итог по всем студентам ---")
        try:
            overall_avg = self.average_grade()
            print(f"Общий средний балл: {overall_avg:.2f}")
        except ValueError as exc:
            print(f"Общий средний балл недоступен: {exc}")
    
    
        
