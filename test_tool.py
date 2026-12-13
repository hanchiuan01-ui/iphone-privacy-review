import unittest
from tool import run


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(str(run(*['photos', 'location', 'mic', 'camera'])), '檢查共享相簿與位置分享對象')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run(*['other'])
