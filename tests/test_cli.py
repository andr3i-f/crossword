import unittest

from unittest.mock import patch

from crossword.cli import parse_arguments


class TestCrosswordCli(unittest.TestCase):
    def test_parse_arguments(self):
        test_args = ["cli", "--continue-game"]
        with patch("sys.argv", test_args):
            args = parse_arguments()
            self.assertEqual(args.continue_game, True)
