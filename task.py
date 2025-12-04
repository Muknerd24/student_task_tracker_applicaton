import datetime
import random

class Task:
    def __init__(self, title, description, created_at=None, task_id=None):
        self.id = task_id if task_id else random.randint(1000, 9999)
        self.title = title
        self.description = description
        self.created_at = created_at if created_at else datetime.datetime.now().strftime("%Y-%m-%d")


    def to_dick(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at
        }
        
    @staticmethod
    def from_dict(data):
        return Task(
            title = data["title"],
            description= data["description"],
            created_at=data["created_at"],
            task_id=data["id"]

        )    