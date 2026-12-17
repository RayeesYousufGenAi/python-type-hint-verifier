import unittest
from app_mod import check_type_annotations
class T(unittest.TestCase):
    def test_hints(self):
        self.assertTrue(check_type_annotations('def add(a: int, b: int) -> int:\n    return a + b')['fully_typed'])
        self.assertFalse(check_type_annotations('def add(a, b):\n    return a + b')['fully_typed'])
if __name__ == '__main__': unittest.main()
