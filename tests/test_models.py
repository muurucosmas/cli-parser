from models.user import User
from models.project import Project
from models.task import Task


def test_user():
    u = User("Alex", "alex@mail.com")
    assert u.name == "Alex"


def test_project():
    p = Project("CLI Tool")
    assert p.title == "CLI Tool"


def test_task():
    t = Task("Build CLI")
    t.complete()
    assert t.status == "done"