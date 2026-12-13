"""
Private settings for this computer:
- the secret key that signs teacher logins
- the teacher's username and password (the password is stored as a hash, never as plain text)

They are kept in instance/local_settings.json, which .gitignore keeps off GitHub.
To set or change the password, run:  python set_password.py
"""
import json
import os
import secrets

SETTINGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "instance", "local_settings.json")


def load_settings():
    """Return the saved settings, or an empty dict if nothing is saved yet."""
    try:
        with open(SETTINGS_FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def save_settings(settings):
    """Write the settings file, creating the instance folder if needed."""
    os.makedirs(os.path.dirname(SETTINGS_FILE), exist_ok=True)
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)


def get_secret_key():
    """Return this computer's secret key, creating a random one the first time."""
    settings = load_settings()
    if not settings.get("secret_key"):
        settings["secret_key"] = secrets.token_hex(32)
        save_settings(settings)
    return settings["secret_key"]
