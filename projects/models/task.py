class Task:
    def __init__(self, title, project_title, assigned_to=None, status="Pending"):
        self.title = title
        self.project_title = project_title  # Establish Project -> Task linkage
        self.assigned_to = assigned_to if assigned_to else "Unassigned"
        self.status = status

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        valid_statuses = ["Pending", "In Progress", "Complete"]
        if value not in valid_statuses:
            raise ValueError(f"Status must be one of {valid_statuses}")
        self._status = value

    def to_dict(self):
        return {
            "title": self.title,
            "project_title": self.project_title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }

    def __str__(self):
        return f"Task: {self.title} [{self.status}] | Assigned to: {self.assigned_to}"