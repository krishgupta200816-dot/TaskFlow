class Task:
    def __init__(self,id,title,status = "Pending",priority = "Medium",due_date = None):
        self.id = id
        self.title = title
        self.status = status
        self.priority = priority
        self.due_date = due_date

    def mark_completed(self):
        self.status = "Completed"

    def update_title(self, new_title):
        self.title = new_title
        
    def display_task(self):
        print(f"ID: {self.id}")
        print(f"Title: {self.title}")
        print(f"Status: {self.status}")
        print(f"Priority: {self.priority}")
        print(f"Due Date: {self.due_date}")
tasks =[]