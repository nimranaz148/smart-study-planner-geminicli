# 📘 Study Planner CLI — GEMINI.md

## Project Overview

Build a simple and professional *Study Planner CLI* that helps users manage subjects, topics, study sessions, and progress — fully inside the terminal.

## Core Goals

* Add and manage *subjects*
* Add and manage *topics* inside subjects
* Schedule *study sessions*
* Track *progress*
* View *reports* and study summaries
* Clean Rich-based terminal UI
* Simple text-file storage (no database)

## Tech Stack

* *Language:* Python 3.11+
* *CLI Library:* Questionary (menus, prompts)
* *UI Library:* Rich (tables, panels, colors)
* *Storage:* Plain text files
* *Package Manager:* UV

## Main Features to Build

### 1. Subject Management

* Add new subjects (name, description, difficulty)
* List all subjects
* Edit or delete subjects
* Store inside subjects.txt

### 2. Topic Management

* Add topics under a subject (topic name, type, expected study time)
* List topics for any subject
* Edit or delete topics
* Save in same or separate file (subjects.txt or topics.txt)

### 3. Study Sessions

* Schedule a study session:

  * Select subject
  * Select topic
  * Choose date & duration
* View upcoming sessions in a Rich table
* Save in sessions.txt

### 4. Progress Tracking

* Mark a topic as completed or partially completed
* Update progress percentage (0–100 stored as integers)
* Show progress dashboard per subject
* Save in progress.txt

### 5. Reports / Analytics

* Subjects overview
* Topic completion stats
* Daily / weekly study time reports
* Consistency streaks (optional)
* Clean Rich UI tables and colors

## File Structure (Simple)


study-planner/
├── main.py
├── subjects.txt
├── topics.txt
├── sessions.txt
└── progress.txt


## Important Rules

* *Never use floats for progress*
  Store 0–100 as integers only.
* *Always validate user input*
  No empty names or negative numbers.
* *Use Rich tables for all listings*
* *Use Questionary for all menus*

## Expected User Flow

1. User opens CLI
2. Main menu:

   * Manage Subjects
   * Manage Topics
   * Study Sessions
   * Track Progress
   * View Reports
   * Exit
3. Each section leads to simple menu options
4. All data is saved in text files
5. User can return anytime and continue from saved data

## Success Criteria

✔ Subject & topic management works
✔ Sessions can be scheduled
✔ Progress can be updated
✔ Rich tables show clean formatted output
✔ Data persists across runs
✔ No crashes, all inputs validated
✔ Code is clean, readable, and modular