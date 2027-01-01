from unittest import TestCase

from filesystems.exceptions import FileNotFound


class TestFileNotFound(TestCase):
    def test_string_path_with_newline(self):
        error = FileNotFound("first\nsecond")
        self.assertEqual(str(error), error.message + r": 'first\nsecond'")

    def test_no_path(self):
        self.assertEqual(str(FileNotFound()), FileNotFound.message)
