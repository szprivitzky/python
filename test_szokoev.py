import unittest
from szokoev import is_szokoev

class TestSzokoev(unittest.TestCase):

    def test_is_szokoev_divisible_by_400(self):
        self.assertTrue(is_szokoev(2000))

    def test_is_szokoev_divisible_by_100_but_not_400(self):
        self.assertFalse(is_szokoev(1900))

    def test_is_szokoev_divisible_by_4_but_not_100(self):
        self.assertTrue(is_szokoev(2024))

    def test_is_szokoev_not_divisible_by_4(self):
        self.assertFalse(is_szokoev(2023))

if __name__ == '__main__':
    unittest.main()
