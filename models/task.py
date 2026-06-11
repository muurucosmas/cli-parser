class Task:
    def __init__(self, title, assigned_to=""):
        self.title = title
        self.status = "pending"
        self.assigned_to = assigned_to

    def complete(self):
        self.status = "done"

    def __repr__(self):
        return f"Task({self.title}, {self.status})"