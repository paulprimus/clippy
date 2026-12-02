import io
import sys
import unittest
from unittest.mock import patch

from clippy import main


class MainTests(unittest.TestCase):
    def run_main(self, args: list[str], input_text: str) -> str:
        output = io.StringIO()
        with (
            patch.object(sys, "argv", ["clippy", *args]),
            patch.object(sys, "stdin", io.StringIO(input_text)),
            patch.object(sys, "stdout", output),
        ):
            main()
        return output.getvalue()

    def test_raw_mode_outputs_arbitrary_text_without_parsing(self) -> None:
        raw_text = "arbitrary output\r\nnot a git status\n"
        clipboard = []
        with (
            patch("clippy.parse", side_effect=AssertionError("must not parse")),
            patch("clippy._copy_to_clipboard", side_effect=clipboard.append),
        ):
            output = self.run_main(
                ["--raw", "--output", "long", "--save"],
                raw_text,
            )
        self.assertEqual(raw_text, output)
        self.assertEqual([raw_text], clipboard)

    def test_raw_mode_filters_lines_and_saves_the_same_text(self) -> None:
        raw_text = "Info: ready\nERROR: failed\nerror: retry\r\n"
        clipboard = []
        with patch("clippy._copy_to_clipboard", side_effect=clipboard.append):
            output = self.run_main(
                ["--raw", "--path", "error", "--ignore-case", "--save"],
                raw_text,
            )
        expected = "ERROR: failed\nerror: retry\r\n"
        self.assertEqual(expected, output)
        self.assertEqual([expected], clipboard)

    def test_default_mode_still_formats_git_status(self) -> None:
        status = (
            "1 .M N... 100644 100644 100644 "
            f"{'a' * 40} {'b' * 40} src/file.py\n"
        )
        self.assertEqual(".M src/file.py\n", self.run_main([], status))


if __name__ == "__main__":
    unittest.main()
