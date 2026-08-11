class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, rate):
        if 10 > rate > 0:
            if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached[0]:
                if lecturer.grades.get(course):
                    lecturer.grades[course].append(rate)
                else:
                    lecturer.grades[course] = [rate]
            else:
                return f"Ошибка"
        else:
            return f"Ошибка"

    def __str__(self):
        len_grades = 0
        sum_grades = 0
        for el in self.grades.values():
            len_grades += len(el)
            sum_grades += sum(el)
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {(sum_grades / len_grades) if len_grades > 0 else 0}\nКурсы в процессе изучения: {" ,".join(self.courses_in_progress)}\nЗавершенные курсы: {" ,".join(self.finished_courses)}\nКурсы в процессе изучения: {" ,".join(self.courses_in_progress)}\nЗавершенные курсы: {" ,".join(self.finished_courses)}"

    def __eq__(self, value):
        x_len_grades = 0
        x_sum_grades = 0
        for el in self.grades.values():
            x_len_grades += len(el)
            x_sum_grades += sum(el)

        y_len_grades = 0
        y_sum_grades = 0
        for el in value.grades.values():
            y_len_grades += len(el)
            y_sum_grades += sum(el)
        return (x_sum_grades / x_len_grades) if x_len_grades > 0 else 0 == (y_sum_grades / y_len_grades) if y_len_grades > 0 else 0

    def __lt__(self, value):
        x_len_grades = 0
        x_sum_grades = 0
        for el in self.grades.values():
            x_len_grades += len(el)
            x_sum_grades += sum(el)

        y_len_grades = 0
        y_sum_grades = 0
        for el in value.grades.values():
            y_len_grades += len(el)
            y_sum_grades += sum(el)
        return (x_sum_grades / x_len_grades) if x_len_grades > 0 else 0 < (y_sum_grades / y_len_grades) if y_len_grades > 0 else 0

    def __gt__(self, value):
        x_len_grades = 0
        x_sum_grades = 0
        for el in self.grades.values():
            x_len_grades += len(el)
            x_sum_grades += sum(el)

        y_len_grades = 0
        y_sum_grades = 0
        for el in value.grades.values():
            y_len_grades += len(el)
            y_sum_grades += sum(el)
        return (x_sum_grades / x_len_grades) if x_len_grades > 0 else 0 > (y_sum_grades / y_len_grades) if y_len_grades > 0 else 0

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        
class Lecturer(Mentor):
    grades = dict()
    courses_attached = list()

    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        len_grades = 0
        sum_grades = 0
        for el in self.grades.values():
            len_grades += len(el)
            sum_grades += sum(el)
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {(sum_grades / len_grades) if len_grades > 0 else 0}"

    def __eq__(self, value):
        x_len_grades = 0
        x_sum_grades = 0
        for el in self.grades.values():
            x_len_grades += len(el)
            x_sum_grades += sum(el)

        y_len_grades = 0
        y_sum_grades = 0
        for el in value.grades.values():
            y_len_grades += len(el)
            y_sum_grades += sum(el)
        return (x_sum_grades / x_len_grades) if x_len_grades > 0 else 0 == (y_sum_grades / y_len_grades) if y_len_grades > 0 else 0

    def __lt__(self, value):
        x_len_grades = 0
        x_sum_grades = 0
        for el in self.grades.values():
            x_len_grades += len(el)
            x_sum_grades += sum(el)

        y_len_grades = 0
        y_sum_grades = 0
        for el in value.grades.values():
            y_len_grades += len(el)
            y_sum_grades += sum(el)
        return (x_sum_grades / x_len_grades) if x_len_grades > 0 else 0 < (y_sum_grades / y_len_grades) if y_len_grades > 0 else 0

    def __gt__(self, value):
        x_len_grades = 0
        x_sum_grades = 0
        for el in self.grades.values():
            x_len_grades += len(el)
            x_sum_grades += sum(el)

        y_len_grades = 0
        y_sum_grades = 0
        for el in value.grades.values():
            y_len_grades += len(el)
            y_sum_grades += sum(el)
        return (x_sum_grades / x_len_grades) if x_len_grades > 0 else 0 > (y_sum_grades / y_len_grades) if y_len_grades > 0 else 0

class Reviewer(Mentor):
    courses_attached = list()

    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"
        

def student_mean_grades(students, course):
    mean_grades = []
    for el in students:
        mean_grade = sum(el.grades[course]) / len(el.grades[course])
        mean_grades.append(mean_grade)
        print(mean_grade)
    return sum(mean_grades) / len(mean_grades)

def lecturer_mean_grades(lecturer, course):
    mean_grades = []
    for el in lecturer:
        mean_grade = sum(el.grades[course]) / len(el.grades[course])
        mean_grades.append(mean_grade)
        print(mean_grade)
    return sum(mean_grades) / len(mean_grades)
