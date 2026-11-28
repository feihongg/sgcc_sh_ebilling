#!/usr/bin/env python3
"""Interactively calculate the MD5 value required by SHRQ_PASSWORD.

The plaintext password is read with getpass, so it is not echoed and is never
accepted as a command-line argument. The script does not write files or use the
network; copy the single digest line into a local .env file manually.
"""

from __future__ import annotations

import getpass
import hashlib
import sys


def md5_hex(password: str) -> str:
    """Return the lowercase MD5 digest of the password encoded as UTF-8."""

    if not isinstance(password, str):
        raise TypeError("password must be a string")
    try:
        digest = hashlib.md5(password.encode("utf-8"), usedforsecurity=False)
    except TypeError:  # Python versions before the usedforsecurity keyword.
        digest = hashlib.md5(password.encode("utf-8"))
    return digest.hexdigest()


def main() -> int:
    if len(sys.argv) != 1:
        raise SystemExit("此脚本不接受命令行参数，请直接运行后在隐藏提示中输入密码。")

    password = getpass.getpass("请输入上海燃气原始密码（输入时不会显示）：")
    if not password:
        raise SystemExit("密码不能为空。")
    try:
        print(md5_hex(password))
    finally:
        # Drop our reference as soon as the digest has been printed. Python
        # cannot guarantee zeroization of immutable string objects.
        del password
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

