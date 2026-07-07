# CodeAlpha_Project_Management_Tool — Task 3: Project Management Tool

A Trello/Asana-style collaborative project management tool built with Django.

## Features
- User auth (register/login)
- Create projects, add members by username
- Kanban-style boards (columns) per project — default To Do / In Progress / Done
- Add custom columns
- Create tasks with priority (low/medium/high), due date, and assignees
- Move tasks between columns (dropdown-based drag alternative)
- Task detail page with comments/communication thread
- Django Admin for full management

## Tech Stack
Django 5, SQLite, Bootstrap 5 (CDN, dark theme)

Note: Bonus real-time WebSocket notifications from the brief were scoped out
to keep this submission focused and stable; the core Trello-style workflow
(boards, tasks, assignees, comments) is fully functional.

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install django
python manage.py migrate
python manage.py runserver
```
Visit http://127.0.0.1:8000/

## Admin Login (pre-created for testing)
- Username: `admin`
- Password: `admin123`

## Submission Notes (CodeAlpha)
- Task: Full Stack Development — Task 3: Project Management Tool
- Push to GitHub as: CodeAlpha_Project_Management_Tool
