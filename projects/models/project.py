class Project:
    def __init__(self, title, description, due_date, manager_name):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.manager_name = manager_name  # Establish User -> Project linkage

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "manager_name": self.manager_name
        }

    def __str__(self):
        return f"Project: '{self.title}' (Due: {self.due_date}) Managed by: {self.manager_name}"