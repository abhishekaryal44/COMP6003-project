import unittest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.classroom import Classroom

class TestClassroom(unittest.TestCase):
    def test_get_all(self):
        classrooms = Classroom.get_all()
        self.assertGreater(len(classrooms), 0)
        self.assertIsInstance(classrooms[0], Classroom)
        self.assertTrue(hasattr(classrooms[0], 'roomNum'))

if __name__ == '__main__':
    unittest.main()
