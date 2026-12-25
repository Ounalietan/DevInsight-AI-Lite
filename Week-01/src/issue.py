class Issue:
    def __init__(self, issue_id, title, priority, status):
        self.issue_id = issue_id
        self.title = title
        self.priority = priority
        self.status = status

    def __str__(self):
        return f"ID: {self.issue_id} | Title: {self.title} | Priority: {self.priority} | Status: {self.status}"