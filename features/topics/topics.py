import questionary
from rich.console import Console
from rich.table import Table
import os

console = Console()

TOPICS_FILE = "database/topics.txt"
SUBJECTS_FILE = "database/subjects.txt"


class TopicManager:
    def __init__(self):
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs("database", exist_ok=True)
        if not os.path.exists(TOPICS_FILE):
            with open(TOPICS_FILE, "w") as f:
                f.write("")

    # --- Utility: Read Subjects ---
    def _read_subjects(self):
        subjects = []
        if not os.path.exists(SUBJECTS_FILE):
            return []

        with open(SUBJECTS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(";")
                    if len(parts) == 3:
                        subjects.append(parts[0])  # only name needed
        return subjects

    # --- Utility: Read Topics ---
    def _read_topics(self):
        topics = []
        if not os.path.exists(TOPICS_FILE):
            return []

        with open(TOPICS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(";")
                    if len(parts) == 4:
                        topics.append({
                            "subject": parts[0],
                            "topic": parts[1],
                            "type": parts[2],
                            "time": parts[3]
                        })
        return topics

    # --- Utility: Write Topics ---
    def _write_topics(self, topics):
        with open(TOPICS_FILE, "w") as f:
            for t in topics:
                f.write(f"{t['subject']};{t['topic']};{t['type']};{t['time']}\n")

    # ---------------------------------------------------

    def add_topic(self):
        console.print("\n[bold cyan]Add New Topic[/bold cyan]")

        subjects = self._read_subjects()
        if not subjects:
            console.print("[bold red]No subjects found. Add a subject first.[/bold red]")
            return

        subject = questionary.select(
            "Select subject:",
            choices=subjects
        ).ask()

        topic_name = questionary.text("Enter topic name:").ask()
        if not topic_name:
            console.print("[bold red]Topic name cannot be empty.[/bold red]")
            return

        topic_type = questionary.select(
            "Select topic type:",
            choices=["Theory", "Practical", "Mixed"]
        ).ask()

        time_required = questionary.text(
            "Expected study time (in minutes):"
        ).ask()

        if not time_required.isdigit():
            console.print("[bold red]Study time must be a positive number.[/bold red]")
            return

        topics = self._read_topics()

        # check duplicates
        if any(t["topic"].lower() == topic_name.lower() and t["subject"] == subject for t in topics):
            console.print(f"[bold red]Topic '{topic_name}' already exists in '{subject}'.[/bold red]")
            return

        topics.append({
            "subject": subject,
            "topic": topic_name,
            "type": topic_type,
            "time": time_required
        })

        self._write_topics(topics)
        console.print(f"[bold green]Topic '{topic_name}' added under '{subject}'![/bold green]")

    # ---------------------------------------------------

    def list_topics(self):
        console.print("\n[bold cyan]All Topics[/bold cyan]")

        topics = self._read_topics()

        if not topics:
            console.print("[bold yellow]No topics found.[/bold yellow]")
            return

        table = Table(title="Topics List")
        table.add_column("Subject", style="cyan")
        table.add_column("Topic", style="magenta")
        table.add_column("Type", style="blue")
        table.add_column("Time (min)", style="green")

        for t in topics:
            table.add_row(t["subject"], t["topic"], t["type"], t["time"])

        console.print(table)

    # ---------------------------------------------------

    def edit_topic(self):
        console.print("\n[bold cyan]Edit Topic[/bold cyan]")

        topics = self._read_topics()
        if not topics:
            console.print("[bold yellow]No topics to edit.[/bold yellow]")
            return

        choices = [f"{t['topic']} ({t['subject']})" for t in topics]

        selection = questionary.select(
            "Select topic to edit:",
            choices=choices
        ).ask()

        index = choices.index(selection)
        current = topics[index]

        new_topic = questionary.text(
            f"Enter new topic name (current: {current['topic']}):",
            default=current["topic"]
        ).ask()

        new_type = questionary.select(
            "Select new topic type:",
            choices=["Theory", "Practical", "Mixed"],
            default=current["type"]
        ).ask()

        new_time = questionary.text(
            f"Expected study time (current: {current['time']}):",
            default=current["time"]
        ).ask()

        if not new_time.isdigit():
            console.print("[bold red]Study time must be a number.[/bold red]")
            return

        topics[index] = {
            "subject": current["subject"],
            "topic": new_topic,
            "type": new_type,
            "time": new_time
        }

        self._write_topics(topics)
        console.print("[bold green]Topic updated successfully![/bold green]")

    # ---------------------------------------------------

    def delete_topic(self):
        console.print("\n[bold cyan]Delete Topic[/bold cyan]")

        topics = self._read_topics()
        if not topics:
            console.print("[bold yellow]No topics to delete.[/bold yellow]")
            return

        choices = [f"{t['topic']} ({t['subject']})" for t in topics]

        selection = questionary.select(
            "Select topic to delete:",
            choices=choices
        ).ask()

        index = choices.index(selection)
        name = topics[index]["topic"]

        confirm = questionary.confirm(
            f"Are you sure you want to delete topic '{name}'?"
        ).ask()

        if confirm:
            del topics[index]
            self._write_topics(topics)
            console.print(f"[bold green]Topic '{name}' deleted.[/bold green]")
        else:
            console.print("[bold yellow]Deletion cancelled.[/bold yellow]")

# ---------------------------------------------------

def topic_menu():
    manager = TopicManager()

    while True:
        choice = questionary.select(
            "Topic Management:",
            choices=[
                "Add Topic",
                "List Topics",
                "Edit Topic",
                "Delete Topic",
                "Back to Main Menu"
            ]
        ).ask()

        if choice == "Add Topic":
            manager.add_topic()
        elif choice == "List Topics":
            manager.list_topics()
        elif choice == "Edit Topic":
            manager.edit_topic()
        elif choice == "Delete Topic":
            manager.delete_topic()
        elif choice == "Back to Main Menu":
            break
