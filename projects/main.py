import argparse
from utils.storage_handler import load_data, save_data
from models.user import User
from models.project import Project
from models.task import Task
from rich.console import Console
from rich.table import Table

console = Console()


def handle_add_user(args):
    data = load_data()
    if args.name in data["users"]:
        console.print(f"[bold red]Error:[/bold red] User '{args.name}' already exists.")
        return
    try:
        new_user = User(name=args.name, email=args.email)
        data["users"][args.name] = new_user.to_dict()
        save_data(data)
        console.print(f"[bold green]Success:[/bold green] Created user profile: {new_user}")
    except ValueError as e:
        console.print(f"[bold red]Registration Error:[/bold red] {e}")

def handle_add_project(args):
    data = load_data()
    if args.user not in data["users"]:
        console.print(f"[bold red]Admin Assignment Missing![/bold red] User '{args.user}' does not exist.")
        return
    if args.title in data["projects"]:
        console.print(f"[bold red]Error:[/bold red] Project titled '{args.title}' already tracks system metrics.")
        return
    try:
        new_project = Project(title=args.title, description=args.description, due_date=args.due_date, manager_name=args.user)
        data["projects"][args.title] = new_project.to_dict()
        save_data(data)
        console.print(f"[bold green]Success:[/bold green] Added {new_project}")
    except ValueError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")

def handle_add_task(args):
    data = load_data()
    if args.project not in data["projects"]:
        console.print(f"[bold red]Error:[/bold red] Project target assignment '{args.project}' not found.")
        return
    if args.assignee and args.assignee != "Unassigned" and args.assignee not in data["users"]:
        console.print(f"[bold yellow]Warning:[/bold yellow] Assigned worker '{args.assignee}' does not exist in registry database yet.")
    
    task_key = f"{args.project} -> {args.title}"
    if task_key in data["tasks"]:
        console.print("[bold red]Error:[/bold red] Task context matches duplicates already tracking inside target project timeline.")
        return

    try:
        new_task = Task(title=args.title, project_title=args.project, assigned_to=args.assignee)
        data["tasks"][task_key] = new_task.to_dict()
        save_data(data)
        console.print(f"[bold green]Success:[/bold green] Appended system objective: {new_task}")
    except ValueError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")

def handle_list_users(args):
    data = load_data()
    if not data["users"]:
        console.print("[yellow]No users stored in file system memory.[/yellow]")
        return
    table = Table(title="System User Profiles Collection")
    table.add_column("Username/ID", style="cyan")
    table.add_column("Contact Email Source", style="magenta")
    for u_name, u_info in data["users"].items():
        table.add_row(u_name, u_info["email"])
    console.print(table)

def handle_list_projects(args):
    data = load_data()
    if not data["projects"]:
        console.print("[yellow]No projects discovered inside persistent logs storage.[/yellow]")
        return
    table = Table(title="Global Task-Force Project Tracks")
    table.add_column("Project Name Space", style="green")
    table.add_column("Assigned Lead Manager", style="blue")
    table.add_column("Target Timeline Cutoff", style="yellow")
    table.add_column("Project Context Summary", style="dim")
    
    for title, proj in data["projects"].items():
        if args.user and proj["manager_name"] != args.user:
            continue
        table.add_row(title, proj["manager_name"], proj["due_date"], proj["description"])
    console.print(table)

def handle_complete_task(args):
    data = load_data()
    task_key = f"{args.project} -> {args.title}"
    if task_key not in data["tasks"]:
        console.print(f"[bold red]Error:[/bold red] Could not identify a task with title '{args.title}' under project '{args.project}'.")
        return
    data["tasks"][task_key]["status"] = "Complete"
    save_data(data)
    console.print("[bold green]Success:[/green] Project Objective target updated! Task status flag set to Complete.")


def main():
    parser = argparse.ArgumentParser(description="Python Project Management CLI Utility Architecture.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add-user
    u_parser = subparsers.add_parser("add-user", help="Register a system workspace employee entry.")
    u_parser.add_argument("--name", required=True, help="Unique string system username identifier tag.")
    u_parser.add_argument("--email", required=True, help="Valid corporate user address path link.")

    # project
    p_parser = subparsers.add_parser("add-project", help="Spawns modular initiative tracks targeting a primary assigned resource administrator.")
    p_parser.add_argument("--user", required=True, help="Admin owner tag validation identifier.")
    p_parser.add_argument("--title", required=True, help="Unique identifier project sequence title context string.")
    p_parser.add_argument("--description", default="No description input logs tracked.", help="Project goals breakdown notes.")
    p_parser.add_argument("--due-date", default="2026-06-30", help="Initiative roadmap expected delivery timeframe limit date parameters.")

    # task
    t_parser = subparsers.add_parser("add-task", help="Appends distinct micro objectives inside matching target workflow scopes.")
    t_parser.add_argument("--project", required=True, help="Target tracker environment namespace match context header.")
    t_parser.add_argument("--title", required=True, help="Task specific operational focus title reference string.")
    t_parser.add_argument("--assignee", default="Unassigned", help="Optional profile username reference pointer destination flag.")

    # users
    subparsers.add_parser("list-users", help="Renders system identity directory matrix.")

    # projects
    lp_parser = subparsers.add_parser("list-projects", help="Prints general portfolio trackers layout overview structures.")
    lp_parser.add_argument("--user", default=None, help="Filters visual reporting items grid down exclusively onto single owner identities profiles logs.")

    # complete-task
    c_parser = subparsers.add_parser("complete-task", help="Flags target sub-objective project elements as completely resolved logs items safely.")
    c_parser.add_argument("--project", required=True, help="Parent context namespace matching tracker field header identification tag.")
    c_parser.add_argument("--title", required=True, help="Target context title identifier reference string string.")

    args = parser.parse_args()

    # Route Commands
    commands = {
        "add-user": handle_add_user,
        "add-project": handle_add_project,
        "add-task": handle_add_task,
        "list-users": handle_list_users,
        "list-projects": handle_list_projects,
        "complete-task": handle_complete_task,
    }

    commands[args.command](args)

if __name__ == "__main__":
    main()