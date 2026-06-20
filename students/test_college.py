from students.college import College
from students.student import Student
from unittest import TestCase, main

student1 = Student(2, 'John', 80)
student2 = Student(1, 'Jane', 90)
student3 = Student(4, 'Bob', 75)
student4 = Student(3, 'Alice', 80)

students = [student1, student2, student3, student4]

class TestCollege(TestCase):
    def setUp(self):
        self.__college = College()
        for student in students:
            self.__college.add_student(student)

    def test_add_existing_student(self):
        with self.assertRaises(ValueError):
            self.__college.add_student(student1)

    def test_add_non_existing_student(self):
        student5 = Student(5, 'Mike', 95)
        self.__college.add_student(student5)
        self.assertIn(student5, self.__college.get_students_sorted_by_id())
        self.assertIn(student5, self.__college.get_students_sorted_by_score())

    def test_remove_existing_student(self):
        self.__college.remove_student(student1)
        self.assertNotIn(student1, self.__college.get_students_sorted_by_id())
        self.assertNotIn(student1, self.__college.get_students_sorted_by_score())

    def test_get_students_sorted_by_id(self):
        students_sorted_by_id = self.__college.get_students_sorted_by_id()
        self.assertListEqual([student2, student1, student4, student3], students_sorted_by_id)

    def test_get_students_sorted_by_score(self):
        students_sorted_by_score = self.__college.get_students_sorted_by_score()
        self.assertListEqual([student3, student1, student4, student2], students_sorted_by_score)

    def test_get_students_by_scores_between(self):
        students_by_scores_between = self.__college.get_students_by_scores_between(80, 90)
        self.assertListEqual([student1, student4, student2], students_by_scores_between)

        students_by_scores_between = self.__college.get_students_by_scores_between(75, 80)
        self.assertListEqual([student3, student1, student4], students_by_scores_between)

        students_by_scores_between = self.__college.get_students_by_scores_between(95, 100)
        self.assertListEqual([], students_by_scores_between)


if __name__ == "__main__":
    main()
