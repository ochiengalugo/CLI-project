from datetime import datetime

class Project:
    def __init__(self, title: str, description: str, due_date: str, manager_name: str):
        self.title = title
        self.description = description
        self.due_date = due_date  
        self.manager_name = manager_name  

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value: str):
        
        try:
            datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date format. Expected YYYY-MM-DD.")
        self._due_date = value

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "manager_name": self.manager_name
        }

    def __str__(self):
        return f"Project: {self.title} (Due: {self.due_date}) | Managed by: {self.manager_name}"