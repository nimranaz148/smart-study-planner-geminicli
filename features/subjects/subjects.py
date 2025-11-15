import questionary
from rich.console import Console
from rich.table import Table
import os

console = Console()
SUBJECTS_FILE = "database/subjects.txt"

class SubjectManager:
    def __init__(self):
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs(os.path.dirname(SUBJECTS_FILE), exist_ok=True)
        if not os.path.exists(SUBJECTS_FILE):
            with open(SUBJECTS_FILE, "w") as f:
                f.write("") # Ensure the file is created if it doesn't exist

    def _read_subjects(self):
        subjects = []
        try:
            with open(SUBJECTS_FILE, "r") as f:
                for line in f:
                    if line.strip():
                        parts = line.strip().split(";")
                        if len(parts) == 3:
                            subjects.append({
                                "name": parts[0],
                                "description": parts[1],
                                "difficulty": parts[2]
                            })
            return subjects
        except FileNotFoundError:
            return []

    def _write_subjects(self, subjects):
        with open(SUBJECTS_FILE, "w") as f:
            for subject in subjects:
                f.write(f"{subject['name']};{subject['description']};{subject['difficulty']}\n")

    def add_subject(self):
        console.print("\n[bold cyan]Add New Subject[/bold cyan]")
        name = questionary.text("Enter subject name:").ask()
        if not name:
            console.print("[bold red]Subject name cannot be empty.[/bold red]")
            return

        subjects = self._read_subjects()
        if any(s['name'].lower() == name.lower() for s in subjects):
            console.print(f"[bold red]Subject '{name}' already exists.[/bold red]")
            return

        description = questionary.text("Enter subject description:").ask()
        if not description:
            console.print("[bold red]Subject description cannot be empty.[/bold red]")
            return

        difficulty = questionary.select(
            "Select difficulty:",
            choices=["Easy", "Medium", "Hard"]
        ).ask()
        if not difficulty:
            console.print("[bold red]Difficulty cannot be empty.[/bold red]")
            return

        subjects.append({"name": name, "description": description, "difficulty": difficulty})
        self._write_subjects(subjects)
        console.print(f"[bold green]Subject '{name}' added successfully![/bold green]")

    def list_subjects(self):
        console.print("\n[bold cyan]All Subjects[/bold cyan]")
        subjects = self._read_subjects()

        if not subjects:
            console.print("[bold yellow]No subjects added yet.[/bold yellow]")
            return

        table = Table(title="Study Subjects")
        table.add_column("Name", style="cyan", no_wrap=True)
        table.add_column("Description", style="magenta")
        table.add_column("Difficulty", style="green")

        for subject in subjects:
            table.add_row(subject['name'], subject['description'], subject['difficulty'])

        console.print(table)

    def edit_subject(self):
        console.print("\n[bold cyan]Edit Subject[/bold cyan]")
        subjects = self._read_subjects()
        if not subjects:
            console.print("[bold yellow]No subjects to edit.[/bold yellow]")
            return

        choices = [s['name'] for s in subjects]
        subject_to_edit_name = questionary.select(
            "Select subject to edit:",
            choices=choices
        ).ask()

        if not subject_to_edit_name:
            return

        subject_index = next((i for i, s in enumerate(subjects) if s['name'] == subject_to_edit_name), None)
        if subject_index is None:
            console.print("[bold red]Subject not found.[/bold red]")
            return

        current_subject = subjects[subject_index]

        new_name = questionary.text(f"Enter new name (current: {current_subject['name']}):", default=current_subject['name']).ask()
        if not new_name:
            console.print("[bold red]Subject name cannot be empty.[/bold red]")
            return

        # Check if new name already exists for another subject
        if any(s['name'].lower() == new_name.lower() and s['name'] != current_subject['name'] for s in subjects):
            console.print(f"[bold red]Subject '{new_name}' already exists.[/bold red]")
            return

        new_description = questionary.text(f"Enter new description (current: {current_subject['description']}):", default=current_subject['description']).ask()
        if not new_description:
            console.print("[bold red]Subject description cannot be empty.[/bold red]")
            return

        new_difficulty = questionary.select(
            f"Select new difficulty (current: {current_subject['difficulty']}):",
            choices=["Easy", "Medium", "Hard"],
            default=current_subject['difficulty']
        ).ask()
        if not new_difficulty:
            console.print("[bold red]Difficulty cannot be empty.[/bold red]")
            return

        subjects[subject_index] = {
            "name": new_name,
            "description": new_description,
            "difficulty": new_difficulty
        }
        self._write_subjects(subjects)
        console.print(f"[bold green]Subject '{new_name}' updated successfully![/bold green]")

    def delete_subject(self):
        console.print("\n[bold cyan]Delete Subject[/bold cyan]")
        subjects = self._read_subjects()
        if not subjects:
            console.print("[bold yellow]No subjects to delete.[/bold yellow]")
            return

        choices = [s['name'] for s in subjects]
        subject_to_delete_name = questionary.select(
            "Select subject to delete:",
            choices=choices
        ).ask()

        if not subject_to_delete_name:
            return

        confirm = questionary.confirm(f"Are you sure you want to delete '{subject_to_delete_name}'? This action cannot be undone.").ask()

        if confirm:
            subjects = [s for s in subjects if s['name'] != subject_to_delete_name]
            self._write_subjects(subjects)
            console.print(f"[bold green]Subject '{subject_to_delete_name}' deleted successfully![/bold green]")
        else:
            console.print("[bold yellow]Subject deletion cancelled.[/bold yellow]")

def subject_menu():
    manager = SubjectManager()
    while True:
        choice = questionary.select(
            "Subject Management:",
            choices=[
                "Add Subject",
                "List Subjects",
                "Edit Subject",
                "Delete Subject",
                "Back to Main Menu"
            ]
        ).ask()

        if choice == "Add Subject":
            manager.add_subject()
        elif choice == "List Subjects":
            manager.list_subjects()
        elif choice == "Edit Subject":
            manager.edit_subject()
        elif choice == "Delete Subject":
            manager.delete_subject()
        elif choice == "Back to Main Menu":
            break
