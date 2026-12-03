import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reversenotes


class ReverseNotesTests(unittest.TestCase):
    def test_claim_without_note_is_rejected(self):
        book = reversenotes.Notebook()
        with self.assertRaises(RuntimeError):
            book.claim("parser starts here", "0x1000")

    def test_claim_after_note_is_kept(self):
        book = reversenotes.Notebook()
        book.note("function prologue", "0x1000", False, "push rbp at the address")
        record = book.claim("prologue found", "0x1000")
        self.assertEqual(record["notes"], 1)
        self.assertEqual(len(book.findings), 1)

    def test_disproved_hypothesis_is_stored(self):
        book = reversenotes.Notebook()
        book.note("network call", "0x2000", True, "no syscall in the block")
        self.assertTrue(book.entries[0]["disproved"])

    def test_note_for_other_address_does_not_unlock_claim(self):
        book = reversenotes.Notebook()
        book.note("data", "0x3000", False, "string table")
        with self.assertRaises(RuntimeError):
            book.claim("code", "0x1000")

    def test_blank_hypothesis_rejected(self):
        book = reversenotes.Notebook()
        with self.assertRaises(ValueError):
            book.note(" ", "0x1", False, "evidence")


if __name__ == "__main__":
    unittest.main()
