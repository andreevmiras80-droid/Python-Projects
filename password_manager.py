from cryptography.fernet import Fernet
import json
from pathlib import Path

class PasswordEntry:
    def __init__(self, service, username, password):
        self.service = service
        self.username = username
        self.password = password
        if not isinstance(service, str) or not service:
            raise ValueError("Service must be a non-empty string")
        if not isinstance(username, str) or not username:
            raise ValueError("Username must be a non-empty string")
        if not isinstance(password, str) or not password:
            raise ValueError("Password must be a non-empty string")

    def to_dict(self):
        return {
            "service": self.service,
            "username": self.username,
            "password": self.password
        }

class PasswordManager:
    def __init__(self, file_path, key_path="secret.key"):
        self.file_path = Path(file_path)
        self.key_path = Path(key_path)
        self.cipher = self._init_cipher()
        self.entries = []
        self.load_entries()

    def _init_cipher(self):
        if not self.key_path.exists():
            key = Fernet.generate_key()
            with open(self.key_path, "wb") as key_file:
                key_file.write(key)
        else:
            with open(self.key_path, "rb") as key_file:
                key = key_file.read()
        return Fernet(key)

    def encrypt_password(self, password: str) -> str:
        return self.cipher.encrypt(password.encode()).decode()

    def decrypt_password(self, encrypted_password: str) -> str:
        return self.cipher.decrypt(encrypted_password.encode()).decode()

    def load_entries(self):
        if not self.file_path.exists():
            self.entries = []
            return

        try:
            with open(self.file_path, "r", encoding="utf-8-sig") as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Некорректный JSON в {self.file_path}: {e}") from e

        if not isinstance(data, list):
            raise ValueError("Верхний уровень JSON должен быть списком")

        for entry_data in data:
            if not isinstance(entry_data, dict):
                raise ValueError("Каждая запись в списке должна быть словарём")
            
            decrypted_password = self.decrypt_password(entry_data['password'])
            
            entry = PasswordEntry(
                entry_data['service'], 
                entry_data['username'], 
                decrypted_password
            )
            self.entries.append(entry)

    def save_entries(self):
        data_to_save = []
        for entry in self.entries:
            entry_dict = entry.to_dict()
            entry_dict['password'] = self.encrypt_password(entry_dict['password'])
            data_to_save.append(entry_dict)

        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(data_to_save, f, ensure_ascii=False, indent=4)

    def add_entry(self, service, username, password):
        entry = PasswordEntry(service, username, password)
        self.entries.append(entry)
        self.save_entries()

    def get_entry(self, service):
        for entry in self.entries:
            if entry.service == service:
                return entry
        return None

    def remove_entry(self, service):
        self.entries = [entry for entry in self.entries if entry.service != service]
        self.save_entries()




 
     