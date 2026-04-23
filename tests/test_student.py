import unittest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.student import Student

class TestStudent(unittest.TestCase):
    def test_get_by_id_valid(self):
        student = Student.get_by_id('S3010001')
        self.assertIsNotNone(student)
        self.assertEqual(student.studName, 'Alice Johnson')
        # Check enrollments
        self.assertGreater(len(student.enrolled_courses), 0)
        self.assertEqual(student.enrolled_courses[0]['courseCode'], 'COMP1001')

    def test_get_by_id_invalid(self):
        student = Student.get_by_id('INVALID_ID')
        self.assertIsNone(student)

if __name__ == '__main__':
    unittest.main()
