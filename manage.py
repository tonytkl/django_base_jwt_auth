#!/usr/bin/env python
import os
import sys
from pathlib import Path

# Add src to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR / "src"))


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "auth_core.settings")
    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
