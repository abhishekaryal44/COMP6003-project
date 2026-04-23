import unittest
import sys
import os

# Add the project root to the python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.program import Program

class TestProgram(unittest.TestCase):
    def test_get_all(self):
        programs = Program.get_all()
        self.assertGreater(len(programs), 0)
        self.assertIsInstance(programs[0], Program)

    def test_get_by_id_valid(self):
        program = Program.get_by_id('UG-CS')
        self.assertIsNotNone(program)
        self.assertEqual(program.progName, 'Bachelor of Computer Science')

    def test_get_by_id_invalid(self):
        program = Program.get_by_id('NON-EXISTENT')
        self.assertIsNone(program)

if __name__ == '__main__':
    unittest.main()
