import json
from pathlib import Path
from cryptography.fernet import Fernet

APP_NAME = "PDFEncryptor"

LICENSE_DIR = Path.home() / "AppData" / "Local" / APP_NAME

LICENSE_FILE = LICENSE_DIR / "license.dat"

KEY_FILE = LICENSE_DIR / "secret.key"


def load_key():

    LICENSE_DIR.mkdir(parents=True, exist_ok=True)

    if not KEY_FILE.exists():

        key = Fernet.generate_key()

        with open(KEY_FILE, "wb") as f:
            f.write(key)

    with open(KEY_FILE, "rb") as f:
        return f.read()


cipher = Fernet(load_key())


def save_license(data):

    LICENSE_DIR.mkdir(parents=True, exist_ok=True)

    encrypted = cipher.encrypt(
        json.dumps(data).encode()
    )

    with open(LICENSE_FILE, "wb") as file:
        file.write(encrypted)


def load_license():

    if not LICENSE_FILE.exists():
        return None

    with open(LICENSE_FILE, "rb") as file:

        encrypted = file.read()

    decrypted = cipher.decrypt(encrypted)

    return json.loads(decrypted.decode())


def license_exists():

    return LICENSE_FILE.exists()