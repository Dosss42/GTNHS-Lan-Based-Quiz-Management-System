"""
Set or change the teacher login for GTNHS Smart Quiz.

Run it from the project folder:
    .\\.venv-1\\Scripts\\python.exe set_password.py

The password is saved as a hash in instance/local_settings.json, which is not
uploaded to GitHub. The new login works right away; no restart is needed.
"""
import getpass

from werkzeug.security import generate_password_hash

from local_settings import load_settings, save_settings

MIN_LENGTH = 8


def main():
    settings = load_settings()
    current_username = settings.get("username", "admin")

    username = input(f"Username [{current_username}]: ").strip() or current_username

    while True:
        password = getpass.getpass("New password (it stays hidden while you type): ")
        if len(password) < MIN_LENGTH:
            print(f"Use at least {MIN_LENGTH} characters.")
            continue
        if getpass.getpass("Type the password again: ") != password:
            print("The two passwords don't match. Try again.")
            continue
        break

    settings["username"] = username
    settings["password_hash"] = generate_password_hash(password)
    save_settings(settings)
    print(f"Saved. Log in as '{username}' with your new password. admin/admin no longer works.")


if __name__ == "__main__":
    main()
