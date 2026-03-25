class Task:
    def __init__(self, id, title, description):
        self.id = id
        self.title = title
        self.description = description


class TaskRepository:
    def __init__(self):
        self.tasks = []
        self.counter = 1

    def get_all(self):
        return self.tasks

    def create(self, title, description):
        task = Task(self.counter, title, description)
        self.tasks.append(task)
        self.counter += 1