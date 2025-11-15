# import questionary
# from rich.console import Console
# from features.subjects.subjects import subject_menu
# from features.topics.topics import topic_menu
# from features.sessions.sessions import session_menu
# from features.progress.progress import progress_menu
# from features.analytics.analytics import reports_menu 

# console = Console()


# def manage_subjects():
#     console.print("[bold blue]Managing Subjects...[/bold blue]")
#     subject_menu()
#     input("Press any key to return to main menu...")


# def manage_topics():
#     console.print("[bold blue]Managing Topics...[/bold blue]")
#     topic_menu()
#     input("Press any key to return to main menu...")


# def schedule_sessions():
#     console.print("[bold blue]Scheduling Sessions...[/bold blue]")
#     session_menu()
#     input("Press any key to return to main menu...")


# def track_progress():
#     console.print("[bold blue]Tracking Progress...[/bold blue]")
#     progress_menu()
#     input("Press any key to return to main menu...")


# def view_reports():
#     console.print("[bold blue]Viewing Reports...[/bold blue]")
#     reports_menu()
#     input("Press any key to return to main menu...")


# def main_menu():
#     while True:
#         choice = questionary.select(
#             "Welcome to Study Planner CLI! What would you like to do?",
#             choices=[
#                 "Manage Subjects",
#                 "Manage Topics",
#                 "Study Sessions",
#                 "Track Progress",
#                 "View Reports",
#                 "Exit"
#             ]
#         ).ask()

#         if choice == "Manage Subjects":
#             manage_subjects()
#         elif choice == "Manage Topics":
#             manage_topics()
#         elif choice == "Study Sessions":
#             schedule_sessions()
#         elif choice == "Track Progress":
#             track_progress()
#         elif choice == "View Reports":
#             view_reports()
#         elif choice == "Exit":
#             console.print("[bold green]Exiting Study Planner. Happy studying![/bold green]")
#             break


# def main():
#     main_menu()


# if __name__ == "__main__":
#     main()



import questionary
from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from features.subjects.subjects import subject_menu
from features.topics.topics import topic_menu
from features.sessions.sessions import session_menu
from features.progress.progress import progress_menu
from features.analytics.analytics import reports_menu
import pyfiglet

console = Console()

def display_header():
    # Figlet header
    header_text = pyfiglet.figlet_format("SMART STUDY PLANNER", font="slant")
    console.print(f"[bold magenta]{header_text}[/bold magenta]")
    
    # Author name
    console.print(Align.center("[bold yellow]Author: Nimra Naz[/bold yellow]\n"))


def manage_subjects():
    console.print("[bold blue]Managing Subjects...[/bold blue]")
    subject_menu()
    input("Press any key to return to main menu...")


def manage_topics():
    console.print("[bold blue]Managing Topics...[/bold blue]")
    topic_menu()
    input("Press any key to return to main menu...")


def schedule_sessions():
    console.print("[bold blue]Scheduling Sessions...[/bold blue]")
    session_menu()
    input("Press any key to return to main menu...")


def track_progress():
    console.print("[bold blue]Tracking Progress...[/bold blue]")
    progress_menu()
    input("Press any key to return to main menu...")


def view_reports():
    console.print("[bold blue]Viewing Reports...[/bold blue]")
    reports_menu()
    input("Press any key to return to main menu...")


def main_menu():
    while True:
        display_header()  # Display header every time menu shows
        choice = questionary.select(
            "What would you like to do?",
            choices=[
                "Manage Subjects",
                "Manage Topics",
                "Study Sessions",
                "Track Progress",
                "View Reports",
                "Exit"
            ]
        ).ask()

        if choice == "Manage Subjects":
            manage_subjects()
        elif choice == "Manage Topics":
            manage_topics()
        elif choice == "Study Sessions":
            schedule_sessions()
        elif choice == "Track Progress":
            track_progress()
        elif choice == "View Reports":
            view_reports()
        elif choice == "Exit":
            console.print("[bold green]Exiting Study Planner. Happy studying![/bold green]")
            break


def main():
    main_menu()


if __name__ == "__main__":
    main()
