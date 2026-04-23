import unittest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.course import Course

class TestCourse(unittest.TestCase):
    def test_search_valid(self):
        # UG-CS Semester 1 should have courses based on seed data
        courses = Course.search('UG-CS', 1)
        self.assertGreater(len(courses), 0)
        self.assertEqual(courses[0].progID, 'UG-CS')
        self.assertEqual(courses[0].semester, 1)

    def test_search_no_results(self):
        courses = Course.search('UG-CS', 99)
        self.assertEqual(len(courses), 0)

    def test_get_by_code(self):
        course = Course.get_by_code('COMP1001')
        self.assertIsNotNone(course)
        self.assertEqual(course.courseName, 'Introduction to Programming')

if __name__ == '__main__':
    unittest.main()
