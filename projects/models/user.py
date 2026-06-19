class User:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email 

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value: str):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address format.")
        self._email = value

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email
        }

    def __str__(self):
        return f"User: {self.name} | Contact: {self.email}"