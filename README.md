# Pollster

A Django learning project for creating polls, selecting choices and exploring relational modeling of user votes.

## What the repository contains

- Poll question and choice models, with an additional vote model linking a user, question and selected choice.
- A relational uniqueness constraint on the user/question pair, intended to prevent duplicate votes.
- Django templates for the poll list, detail form and results page.
- Admin registration and database migrations.

## Getting started

Use Python 3.12+ and a compatible Django version (the repository was generated with Django 6.0).

```bash
git clone https://github.com/virendrachaudhary29/pollster.git
cd pollster/pollster_project/pollster
python -m venv .venv
```

Activate the virtual environment, then run:

```bash
python -m pip install "Django>=6.0,<6.1"
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Use a fresh local SQLite database rather than a committed database file. Open http://127.0.0.1:8000/admin/ to add example poll questions and options, then browse http://127.0.0.1:8000/polls/.

## Data model

```mermaid
erDiagram
    QUESTION ||--o{ CHOICE : has
    QUESTION ||--o{ VOTE : receives
    CHOICE ||--o{ VOTE : is_selected
    USER ||--o{ VOTE : casts
```

## Current implementation status

The repository contains an evolving school/learning application. The vote model and its uniqueness constraint are in place, but the existing vote view and results template still assume a legacy vote counter on Choice. The next step is to wire the view to authenticated Vote records and count them in the results page. The workflow should not be presented as production-ready until this is fixed and tested.

## Next steps

- Connect authentication, validate submitted choices and use the Vote model for submissions and results.
- Test duplicate votes, anonymous access, invalid choices and successful results.
- Replace development configuration with environment-based secrets and exclude generated data.
- Add CI and project screenshots after verifying the full workflow.
