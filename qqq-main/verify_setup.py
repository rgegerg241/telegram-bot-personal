#!/usr/bin/env python3
"""Verify that the bot setup is complete and correct."""

import os
import sys
from pathlib import Path


def check_file_exists(filepath, description):
    """Check if a file exists."""
    if Path(filepath).exists():
        print(f"✓ {description}: Found")
        return True
    else:
        print(f"✗ {description}: Missing")
        return False


def check_env_file():
    """Check if .env file exists and has required variables."""
    if not Path(".env").exists():
        print("✗ .env file: Missing")
        print("  → Copy .env.example to .env and fill in your values")
        return False

    print("✓ .env file: Found")

    required_vars = [
        "TELEGRAM_API_ID",
        "TELEGRAM_API_HASH",
        "BOT_TOKEN",
        "OWNER_ID",
        "OPENAI_API_KEY"
    ]

    missing_vars = []
    with open(".env", "r") as f:
        content = f.read()
        for var in required_vars:
            if var not in content or f"{var}=" not in content:
                missing_vars.append(var)

    if missing_vars:
        print(f"  ⚠ Missing or empty variables: {', '.join(missing_vars)}")
        return False
    else:
        print("  ✓ All required variables present")
        return True


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"✗ Python version: {version.major}.{version.minor}.{version.micro} (requires 3.8+)")
        return False


def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = [
        "pyrogram",
        "openai",
        "aiosqlite",
        "dotenv",
        "tenacity"
    ]

    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ Package '{package}': Installed")
        except ImportError:
            print(f"✗ Package '{package}': Not installed")
            missing_packages.append(package)

    if missing_packages:
        print(f"\n  → Install missing packages: pip install -r requirements.txt")
        return False

    return True


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("Human User Bot - Setup Verification")
    print("=" * 60)
    print()

    checks = []

    print("Checking Python version...")
    checks.append(check_python_version())
    print()

    print("Checking project files...")
    checks.append(check_file_exists("bot/__init__.py", "bot package"))
    checks.append(check_file_exists("bot/main.py", "main.py"))
    checks.append(check_file_exists("bot/config.py", "config.py"))
    checks.append(check_file_exists("bot/behavior.py", "behavior.py"))
    checks.append(check_file_exists("bot/history.py", "history.py"))
    checks.append(check_file_exists("bot/ai_handler.py", "ai_handler.py"))
    checks.append(check_file_exists("requirements.txt", "requirements.txt"))
    checks.append(check_file_exists(".env.example", ".env.example"))
    checks.append(check_file_exists("stickers.json", "stickers.json"))
    print()

    print("Checking environment configuration...")
    checks.append(check_env_file())
    print()

    print("Checking dependencies...")
    checks.append(check_dependencies())
    print()

    print("=" * 60)
    if all(checks):
        print("✓ All checks passed! You're ready to run the bot.")
        print("\nTo start the bot, run:")
        print("  python -m bot.main")
        print("  or")
        print("  python run.py")
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        sys.exit(1)
    print("=" * 60)


if __name__ == "__main__":
    main()
