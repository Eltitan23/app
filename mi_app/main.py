from app_window import AppWindow
from task_service import TaskService
from task_repository import TaskRepository

repo = TaskRepository()
service = TaskService(repo)

app = AppWindow(service)
app.mainloop()