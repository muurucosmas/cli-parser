import argparse
from utils.storage import load_data, save_data


# ---------- USER ----------
def add_user(args):
    data = load_data()

    data["users"].append({
        "name": args.name,
        "email": args.email,
        "projects": []
    })

    save_data(data)
    print("User added")


# ---------- PROJECT ----------
def add_project(args):
    data = load_data()

    for user in data["users"]:
        if user["name"] == args.user:
            user["projects"].append({
                "title": args.title,
                "description": args.description,
                "due_date": args.due_date,
                "tasks": []
            })
            save_data(data)
            print("Project added")
            return

    print("User not found")


# ---------- TASK ----------
def add_task(args):
    data = load_data()

    for user in data["users"]:
        for project in user["projects"]:
            if project["title"] == args.project:
                project["tasks"].append({
                    "title": args.title,
                    "status": "pending",
                    "assigned_to": args.assigned_to
                })
                save_data(data)
                print("Task added")
                return

    print("Project not found")


def complete_task(args):
    data = load_data()

    for user in data["users"]:
        for project in user["projects"]:
            for task in project["tasks"]:
                if task["title"] == args.title:
                    task["status"] = "done"
                    save_data(data)
                    print("Task completed")
                    return

    print("Task not found")


# ---------- CLI SETUP ----------
def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers()

    # USER
    u = subparsers.add_parser("add-user")
    u.add_argument("--name", required=True)
    u.add_argument("--email", required=True)
    u.set_defaults(func=add_user)

    # PROJECT
    p = subparsers.add_parser("add-project")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--due_date", default="")
    p.set_defaults(func=add_project)

    # TASK
    t = subparsers.add_parser("add-task")
    t.add_argument("--project", required=True)
    t.add_argument("--title", required=True)
    t.add_argument("--assigned_to", default="")
    t.set_defaults(func=add_task)

    # COMPLETE TASK
    c = subparsers.add_parser("complete-task")
    c.add_argument("--title", required=True)
    c.set_defaults(func=complete_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()