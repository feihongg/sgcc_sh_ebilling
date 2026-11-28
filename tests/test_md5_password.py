import importlib.util
from pathlib import Path
import unittest


MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "md5_password.py"
SPEC = importlib.util.spec_from_file_location("md5_password", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load md5_password.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class Md5PasswordTests(unittest.TestCase):
    def test_utf8_digest(self):
        # Synthetic value only; never use a real account password in tests.
        password = "S3cret-示例!"
        self.assertEqual(
            MODULE.md5_hex(password),
            "7aa035576b4fb6078450767a558e2ef3",
        )

    def test_digest_shape(self):
        digest = MODULE.md5_hex("synthetic-password")
        self.assertRegex(digest, r"^[0-9a-f]{32}$")


if __name__ == "__main__":
    unittest.main()

