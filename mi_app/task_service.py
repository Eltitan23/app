class TaskService:
    def __init__(self, repository):
        self.repository = repository

    def get_all_task(self):
        return self.repository.get_all()

    def create_task(self, title, description):
        self.repository.create(title, description)