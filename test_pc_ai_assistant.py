import unittest
from datetime import datetime
from unittest.mock import patch

from pc_ai_assistant import PCAssistant


class LocalUtilityTests(unittest.TestCase):
    def setUp(self):
        with patch("pc_ai_assistant.OpenAI", None):
            self.assistant = PCAssistant()
        for target in ("subprocess.Popen", "subprocess.run", "os.system", "PCAssistant.ask_ai"):
            guard = patch("pc_ai_assistant." + target)
            mock = guard.start()
            self.addCleanup(guard.stop)
            self.addCleanup(mock.assert_not_called)

    def test_help_and_missing_command(self):
        self.assertIn("echo <text>", self.assistant.run("/shell help"))
        self.assertTrue(self.assistant.run("/shell").startswith("❌"))

    def test_only_exact_commands(self):
        for command in ("lsmore", "date -s today", "pwd | ls", "ls ../", "ls -l",
                        "whoami && date", "ls; date", "pwd > file", "date\nls", "echo"):
            with self.subTest(command=command):
                self.assertTrue(self.assistant.run("/shell " + command).startswith("❌"))

    def test_echo_is_literal(self):
        value = 'hello  "$HOME" & date | ls > file $(pwd)'
        self.assertEqual(self.assistant.run("/shell echo " + value), "✅ Shell output:\n" + value)

    def test_date_has_offset(self):
        result = self.assistant.run("/shell date")
        self.assertIsNotNone(datetime.fromisoformat(result.split("\n")[1]).tzinfo)

    def test_user_and_directory(self):
        with patch("os.getcwd", return_value="/demo"), patch("getpass.getuser", return_value="test"):
            self.assertEqual(self.assistant.run("/shell pwd"), "✅ Shell output:\n/demo")
            self.assertEqual(self.assistant.run("/shell whoami"), "✅ Shell output:\ntest")

    def test_listing(self):
        with patch("os.listdir", return_value=["z", ".secret", "a", "b\x1b[2J"]) as listing:
            self.assertEqual(self.assistant.run("/shell ls"), "✅ Shell output:\na\nb\\x1b[2J\nz")
            listing.assert_called_once_with(".")
        with patch("os.listdir", return_value=[]):
            self.assertIn("no visible entries", self.assistant.run("/shell ls"))

    def test_access_error(self):
        with patch("os.listdir", side_effect=PermissionError("denied")):
            self.assertTrue(self.assistant.run("/shell ls").startswith("❌"))
