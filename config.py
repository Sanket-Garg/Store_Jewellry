import os
from cryptography.fernet import Fernet

# Fixed encryption key for testing (replace later with secure/env key)
ENCRYPTION_KEY = b"wR9Qw3J6fJ5eV8m3X2s9A4r1H0kT6uP1gY8xB2vN3zQ="
fernet = Fernet(ENCRYPTION_KEY)

# Database URL
DATABASE_URL = os.environ.get("JEWELRY_DB", "sqlite:///jewelry_demo.db")
