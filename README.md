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
python -m pip install -r ../../requirements.txt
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

## Voting flow

Create a user with the Django admin or `createsuperuser`, sign in, and submit one vote for a question. Votes are stored as separate relational records, and the database uniqueness constraint prevents duplicate votes for a user/question pair. Results count actual vote records rather than an older mutable counter. Anonymous users are redirected to login, and choices from another question are rejected.

## Tests

From `pollster_project/pollster`:

```bash
python manage.py test polls
```

Seven tests cover login, authenticated voting and results, repeated submissions, missing and cross-question choices, and HTTP method validation. Verified locally with Python 3.12 and Django 6.0.11 using a fresh in-memory test database. Concurrent-request testing remains a future improvement.

## Next steps

- Replace development configuration with environment-based secrets and remove previously committed generated data after reviewing it.
- Add CI, registration, and screenshots.
- Review production security requirements before public deployment.
