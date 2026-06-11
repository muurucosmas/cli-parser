from models.user import User
from models.project import Project
from models.task import Task


def test_user_creation():
    user = User("Alex", "alex@mail.com")
    assert user.name == "Alex"
    assert user.email == "alex@mail.com"


def test_project_creation():
    project = Project("CLI Tool")
    assert project.title == "CLI Tool"


def test_task_completion():
    task = Task("Build CLI")
    task.complete()
    assert task.status == "done"