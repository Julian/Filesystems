from sys import getrecursionlimit
from unittest import TestCase

from pyrsistent import s

from filesystems import Path, exceptions, memory
from filesystems.tests.common import (
    InvalidModeMixin,
    NonExistentChildMixin,
    OpenAppendNonExistingFileMixin,
    OpenFileMixin,
    OpenWriteNonExistingFileMixin,
    SymbolicLoopMixin,
    TestFS,
    WriteLinesMixin,
)


class TestMemory(TestFS, TestCase):
    FS = staticmethod(memory.FS)

    def test_children_of_root(self):
        fs = self.FS()
        self.assertFalse(fs.children(Path.root()))

    def test_children_of_nonempty_root(self):
        fs = self.FS()
        fs.touch(Path("file"))
        self.assertEqual(fs.children(Path.root()), s(Path("file")))

    def test_instances_are_independent(self):
        fs = self.FS()
        fs.touch(Path("file"))
        self.assertTrue(fs.exists(Path("file")))
        self.assertFalse(self.FS().exists(Path("file")))

    def test_realpath_long_link_chain(self):
        fs = self.FS()
        target = Path("target")
        link = target
        for index in range(getrecursionlimit() + 1):
            previous, link = link, Path(str(index))
            fs.link(source=previous, to=link)

        self.assertEqual(fs.realpath(link / "child"), target / "child")

    def test_realpath_reuses_a_completed_link(self):
        fs = self.FS()
        directory = fs.create_directory(Path("directory"))
        link = directory / "back"
        fs.link(source=directory, to=link)

        self.assertEqual(
            fs.realpath(link.descendant("back", "child")),
            directory / "child",
        )

    def test_realpath_link_to_own_child(self):
        fs = self.FS()
        link = Path("loop")
        fs.link(source=link / "child", to=link)

        with self.assertRaises(exceptions.SymbolicLoop):
            fs.realpath(link)


class TestMemoryInvalidMode(InvalidModeMixin, TestCase):
    FS = staticmethod(memory.FS)


class TestMemoryOpenFile(OpenFileMixin, TestCase):
    FS = staticmethod(memory.FS)


class TestMemoryOpenWriteNonExistingFile(
    OpenWriteNonExistingFileMixin,
    TestCase,
):
    FS = staticmethod(memory.FS)


class TestMemoryOpenAppendNonExistingFile(
    OpenAppendNonExistingFileMixin,
    TestCase,
):
    FS = staticmethod(memory.FS)


class TestMemoryWriteLines(WriteLinesMixin, TestCase):
    FS = staticmethod(memory.FS)


class TestNonExistentChild(NonExistentChildMixin, TestCase):
    FS = staticmethod(memory.FS)


class TestSymbolicLoops(SymbolicLoopMixin, TestCase):
    FS = staticmethod(memory.FS)
