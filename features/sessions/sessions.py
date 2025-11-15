import questionary
from rich.console import Console
from rich.table import Table
import os
from datetime import datetime

console = Console()

SESSIONS_FILE = "database/sessions.txt"
SUBJECTS_FILE = "database/subjects.txt"
TOPICS_FILE = "database/topics.txt"


class SessionManager:
    def __init__(self):
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs("database", exist_ok=True)
        if not os.path.exists(SESSIONS_FILE):
            with open(SESSIONS_FILE, "w") as f:
                f.write("")

    # --- Read helper functions ---

    def _read_subjects(self):
        if not os.path.exists(SUBJECTS_FILE):
            return []

        subjects = []
        with open(SUBJECTS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    name = line.split(";")[0]
                    subjects.append(name)
        return subjects

    def _read_topics(self, subject):
        topics = []
        if not os.path.exists(TOPICS_FILE):
            return []

        with open(TOPICS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(";")
                    if len(parts) == 4 and parts[0] == subject:
                        topics.append(parts[1])
        return topics

    def _read_sessions(self):
        sessions = []
        if not os.path.exists(SESSIONS_FILE):
            return sessions

        with open(SESSIONS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(";")
                    if len(parts) == 4:
                        sessions.append({
                            "subject": parts[0],
                            "topic": parts[1],
                            "date": parts[2],
                            "duration": parts[3]
                        })
        return sessions

    def _write_sessions(self, sessions):
        with open(SESSIONS_FILE, "w") as f:
            for s in sessions:
                f.write(f"{s['subject']};{s['topic']};{s['date']};{s['duration']}\n")

    # -----------------------------------------------------------
    # Add Session
    # -----------------------------------------------------------

    def add_session(self):
        console.print("\n[bold cyan]Schedule a Study Session[/bold cyan]")

        subjects = self._read_subjects()
        if not subjects:
            console.print("[bold red]No subjects found. Add a subject first.[/bold red]")
            return

        subject = questionary.select("Select a subject:", choices=subjects).ask()

        topics = self._read_topics(subject)
        if not topics:
            console.print("[bold red]No topics found under this subject. Add topics first.[/bold red]")
            return

        topic = questionary.select("Select a topic:", choices=topics).ask()

        date_input = questionary.text(
            "Enter study date (YYYY-MM-DD):"
        ).ask()

        # Validate date format
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            console.print("[bold red]Invalid date format. Use YYYY-MM-DD.[/bold red]")
            return

        duration = questionary.text(
            "Enter duration in minutes:"
        ).ask()

        if not duration.isdigit():
            console.print("[bold red]Duration must be a positive number.[/bold red]")
            return

        sessions = self._read_sessions()

        sessions.append({
            "subject": subject,
            "topic": topic,
            "date": date_input,
            "duration": duration
        })

        self._write_sessions(sessions)
        console.print(
            f"[bold green]Session scheduled for {subject} → {topic} on {date_input}![/bold green]"
        )

    # -----------------------------------------------------------
    # List Sessions
    # -----------------------------------------------------------

    def list_sessions(self):
        console.print("\n[bold cyan]All Study Sessions[/bold cyan]")

        sessions = self._read_sessions()
        if not sessions:
            console.print("[bold yellow]No sessions scheduled yet.[/bold yellow]")
            return

        table = Table(title="Scheduled Sessions")
        table.add_column("Subject", style="cyan")
        table.add_column("Topic", style="magenta")
        table.add_column("Date", style="green")
        table.add_column("Duration (min)", style="blue")

        for s in sessions:
            table.add_row(s["subject"], s["topic"], s["date"], s["duration"])

        console.print(table)

    # -----------------------------------------------------------
    # Edit Session
    # -----------------------------------------------------------

    def edit_session(self):
        console.print("\n[bold cyan]Edit Session[/bold cyan]")

        sessions = self._read_sessions()
        if not sessions:
            console.print("[bold yellow]No sessions to edit.[/bold yellow]")
            return

        choices = [
            f"{s['subject']} → {s['topic']} ({s['date']})"
            for s in sessions
        ]

        selection = questionary.select(
            "Select a session to edit:",
            choices=choices
        ).ask()

        index = choices.index(selection)
        current = sessions[index]

        new_date = questionary.text(
            f"Enter new date (current: {current['date']}):",
            default=current["date"]
        ).ask()

        try:
            datetime.strptime(new_date, "%Y-%m-%d")
        except ValueError:
            console.print("[bold red]Invalid date.[/bold red]")
            return

        new_duration = questionary.text(
            f"Enter new duration (current: {current['duration']}):",
            default=current["duration"]
        ).ask()

        if not new_duration.isdigit():
            console.print("[bold red]Duration must be a number.[/bold red]")
            return

        sessions[index]["date"] = new_date
        sessions[index]["duration"] = new_duration

        self._write_sessions(sessions)
        console.print("[bold green]Session updated successfully![/bold green]")

    # -----------------------------------------------------------
    # Delete Session
    # -----------------------------------------------------------

    def delete_session(self):
        console.print("\n[bold cyan]Delete Session[/bold cyan]")

        sessions = self._read_sessions()
        if not sessions:
            console.print("[bold yellow]No sessions to delete.[/bold yellow]")
            return

        choices = [
            f"{s['subject']} → {s['topic']} ({s['date']})"
            for s in sessions
        ]

        selection = questionary.select(
            "Select a session to delete:",
            choices=choices
        ).ask()

        index = choices.index(selection)
        name = sessions[index]["topic"]

        confirm = questionary.confirm(
            f"Are you sure you want to delete the session '{name}'?"
        ).ask()

        if confirm:
            del sessions[index]
            self._write_sessions(sessions)
            console.print(f"[bold green]Session '{name}' deleted.[/bold green]")
        else:
            console.print("[bold yellow]Deletion cancelled.[/bold yellow]")


# -----------------------------------------------------------
# Menu Wrapper
# -----------------------------------------------------------

def session_menu():
    manager = SessionManager()

    while True:
        choice = questionary.select(
            "Study Sessions:",
            choices=[
                "Schedule Session",
                "List Sessions",
                "Edit Session",
                "Delete Session",
                "Back to Main Menu"
            ]
        ).ask()

        if choice == "Schedule Session":
            manager.add_session()
        elif choice == "List Sessions":
            manager.list_sessions()
        elif choice == "Edit Session":
            manager.edit_session()
        elif choice == "Delete Session":
            manager.delete_session()
        elif choice == "Back to Main Menu":
            break
