import json
import os
from task import Task

class TaskManager:
    def __init__(self, file_path="tasks.json"):
        self.file_path=file_path
        self.tasks = []
        self.load_from_file()

    # ************ save and load from file ************
    def load_from_file(self):
        if not os.path.exists(self.file_path):
            self.tasks = []
            return 
        
        try:
            with open(self.file_path, "r") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(item) for item in data]
        except FileNotFoundError:
            print("Task file not found.")
        except json.JSONDecodeError:
            print("Error Decoding JSON")
            self.tasks = []

    def save_to_file(self):
        try:
            with open(self.file_path, "w") as f:
                json.dump([task.to_dict() for task in self.tasks], f, index=4)
        except Exception as e:
            print("Error saving file: ", e)


    # ************* CRUD Operations *********************
     
    def add_task(self, title, description):
        new_task = Task(title, description)
        self.tasks.append(new_task)
        print("Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for i, task in enumerate(self.tasks, start=1):
            print(f"\nTask {i}")
            print(f"ID         : {task.id}")
            print(f"Title      : {task.title}")
            print(f"Description: {task.description}")
            print(f"Created At : {task.created_at}")

    def update_task(self, index, new_title=None, new_description=None):
        try:
            task = self.tasks[index]
            if new_title:
                task.title = new_title
            if new_description:
                task.description = new_description
            print("Task updated successfully!")
        except IndexError:
            print("Error: Invalid task number.")

    def delete_task(self, index):
        try:
            del self.tasks[index]
            print("Task deleted successfully!")
        except IndexError:
            print("Error: Invalid task number.")
               