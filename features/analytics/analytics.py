import questionary
from rich.console import Console
from rich.table import Table
import os
from datetime import datetime

console = Console()

SUBJECTS_FILE = "database/subjects.txt"
TOPICS_FILE = "database/topics.txt"
SESSIONS_FILE = "database/sessions.txt"
PROGRESS_FILE = "database/progress.txt"


class ReportsManager:
    def __init__(self):
        os.makedirs("database", exist_ok=True)

    # --------------------------------------------------
    # Read helper functions
    # --------------------------------------------------

    def _read_subjects(self):
        subjects = []
        if not os.path.exists(SUBJECTS_FILE):
            return subjects

        with open(SUBJECTS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(";")
                    if len(parts) == 3:
                        subjects.append(parts[0])
        return subjects

    def _read_topics(self):
        topics = []
        if not os.path.exists(TOPICS_FILE):
            return topics

        with open(TOPICS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(";")
                    if len(parts) == 4:
                        topics.append({
                            "subject": parts[0],
                            "topic": parts[1],
                            "type": parts[2],
                            "time": int(parts[3])
                        })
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
                            "duration": int(parts[3])
                        })
        return sessions

    # --------------------------------------------------
    # Reports Functions
    # --------------------------------------------------

    def subjects_overview(self):
        subjects = self._read_subjects()
        topics = self._read_topics()
        sessions = self._read_sessions()

        console.print("\n[bold cyan]📘 Subjects Overview[/bold cyan]")

        if not subjects:
            console.print("[bold yellow]No subjects found.[/bold yellow]")
            return

        table = Table(title="Subjects Overview")
        table.add_column("Subject", style="cyan")
        table.add_column("Topics Count", style="magenta")
        table.add_column("Scheduled Sessions", style="green")
        table.add_column("Total Study Time (min)", style="blue")

        for s in subjects:
            topic_count = len([t for t in topics if t["subject"] == s])
            session_count = len([ss for ss in sessions if ss["subject"] == s])
            total_time = sum(ss["duration"] for ss in sessions if ss["subject"] == s)
            table.add_row(s, str(topic_count), str(session_count), str(total_time))

        console.print(table)

    # --------------------------------------------------

    def topic_completion_stats(self):
        # Using progress.txt if available
        console.print("\n[bold cyan]📊 Topic Completion Stats[/bold cyan]")

        if not os.path.exists(PROGRESS_FILE):
            console.print("[bold yellow]No progress data found.[/bold yellow]")
            return

        progress_data = {}
        with open(PROGRESS_FILE, "r") as f:
            for line in f:
                if line.strip():
                    parts = line.strip().split(";")
                    if len(parts) == 3:
                        subject, topic, percent = parts
                        if subject not in progress_data:
                            progress_data[subject] = []
                        progress_data[subject].append((topic, int(percent)))

        table = Table(title="Topic Completion")
        table.add_column("Subject", style="cyan")
        table.add_column("Topic", style="magenta")
        table.add_column("Completion (%)", style="green")

        for subject, topics in progress_data.items():
            for topic, percent in topics:
                table.add_row(subject, topic, str(percent))

        console.print(table)

    # --------------------------------------------------

    def daily_weekly_study_report(self):
        console.print("\n[bold cyan]📅 Daily/Weekly Study Report[/bold cyan]")

        sessions = self._read_sessions()
        if not sessions:
            console.print("[bold yellow]No study sessions found.[/bold yellow]")
            return

        table = Table(title="Study Time Report")
        table.add_column("Date", style="cyan")
        table.add_column("Total Study Time (min)", style="green")

        # Aggregate by date
        report = {}
        for s in sessions:
            date = s["date"]
            report[date] = report.get(date, 0) + s["duration"]

        # Sort dates
        for date in sorted(report.keys()):
            table.add_row(date, str(report[date]))

        console.print(table)

    # --------------------------------------------------

    def consistency_streaks(self):
        console.print("\n[bold cyan]🔥 Consistency Streaks[/bold cyan]")

        sessions = self._read_sessions()
        if not sessions:
            console.print("[bold yellow]No sessions found.[/bold yellow]")
            return

        # Calculate streaks
        dates = sorted(set([datetime.strptime(s["date"], "%Y-%m-%d") for s in sessions]))
        streak = max_streak = 1

        for i in range(1, len(dates)):
            if (dates[i] - dates[i - 1]).days == 1:
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 1

        console.print(f"🔥 Longest study streak: [bold green]{max_streak} days[/bold green]")

# --------------------------------------------------
# Menu Wrapper
# --------------------------------------------------

def reports_menu():
    manager = ReportsManager()

    while True:
        choice = questionary.select(
            "📊 Reports Menu:",
            choices=[
                "Subjects Overview",
                "Topic Completion Stats",
                "Daily/Weekly Study Report",
                "Consistency Streaks",
                "Back to Main Menu"
            ]
        ).ask()

        if choice == "Subjects Overview":
            manager.subjects_overview()
        elif choice == "Topic Completion Stats":
            manager.topic_completion_stats()
        elif choice == "Daily/Weekly Study Report":
            manager.daily_weekly_study_report()
        elif choice == "Consistency Streaks":
            manager.consistency_streaks()
        elif choice == "Back to Main Menu":
            break
