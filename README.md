# CodeVenture Frontend

## Description
CodeVenture is a software developed to teach young kids how to code Python by providing multiple types learning content such as quizzes and tutorials, a progress checker, and gamification elements. This repository houses the frontend of the system, developed using Reflex.

Developed as part of an assignment from FIT1056: Collaborative Engineering for Web Applications in Monash University.

## 👥 Team Members
- Chee Min Hao
- Christine Chiong
- Ong Kai Yun
- Ashley Yow

## 🎮 What This Project Does
- Implements the front-end UI and state management for user registration, login, and dashboards (student, teacher, parent).
- Provides pages and components for learning modules, tutorials, quizzes, and challenges.
- Contains a Reflex app entry (`CodeVenture_FE.py`) for local development.

## 🛠️ Tech Stack
- Python 3.x
- Reflex (front-end framework used)
- Requirements listed in `requirements.txt`

## 📋 Prerequisites
1. Python 3.8+ installed
2. Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## 🚀 Usage

- Initialise the Reflex app:

```bash
reflex init
```

- Run the Reflex app:

```bash
reflex run
```

- To debug the Reflex app:

```bash
reflex run --loglevel debug
```

## ✅ Features Implemented
- User Register & Login
- Student, Teacher & Parent Dashboard
- Learning Modules
- Managing Learning Modules, Tutorial & Quiz
- Challenges

For development, ensure your virtual environment is active and dependencies are installed before running the commands above.