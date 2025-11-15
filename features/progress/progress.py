# features/progress/progress.py

import questionary
from rich.console import Console

console = Console()

def view_progress_summary():
    console.print("\n[bold blue]📊 Overall Study Progress Summary[/bold blue]")
    console.print("- Total Subjects: 0")
    console.print("- Total Topics Completed: 0")
    console.print("- Total Study Sessions: 0")
    console.print("- Time Spent Studying: 0 hours")
    questionary.text("Press ENTER to return.").ask()


def view_subject_wise_progress():
    console.print("\n[bold blue]📘 Subject-wise Progress[/bold blue]")
    console.print("No subjects found yet.")
    questionary.text("Press ENTER to return.").ask()


def update_progress():
    console.print("\n[bold blue]📝 Update Progress[/bold blue]")
    console.print("Feature coming soon...")
    questionary.text("Press ENTER to return.").ask()


def progress_menu():
    while True:
        choice = questionary.select(
            "📊 Progress Tracking Menu:",
            choices=[
                "View Overall Progress Summary",
                "View Subject-wise Progress",
                "Update Progress",
                "Back to Main Menu"
            ]
        ).ask()

        if choice == "View Overall Progress Summary":
            view_progress_summary()
        elif choice == "View Subject-wise Progress":
            view_subject_wise_progress()
        elif choice == "Update Progress":
            update_progress()
        elif choice == "Back to Main Menu":
            break
