# Wiki Encyclopedia

A Django-based wiki encyclopedia that stores entries as Markdown files and renders them as web pages.

This project was built as a learning project to understand how Django routes, views, templates, forms, and file-based data storage work together.

## Features

- View all encyclopedia entries on the index page
- Click an entry name to open its page
- Visit entries directly with URLs like `/wiki/Python`
- Case-insensitive entry lookup
- Support for entry URLs with or without a trailing slash
- Search for entries by exact title or partial match
- Create new Markdown entries
- Edit existing entries
- Open a random entry
- Convert Markdown content to HTML with `markdown2`
- Show an error page when an entry does not exist

## Project Structure

```text
wiki/
├── manage.py
├── wiki/                 # Project settings and root URL config
├── encyclopedia/         # Main Django app
│   ├── templates/        # HTML templates
│   ├── static/           # CSS files
│   ├── views.py          # Request handling logic
│   ├── urls.py           # App URL routes
│   └── util.py           # Helpers for reading/writing Markdown entries
└── entries/              # Markdown encyclopedia entries
```

## How It Works

The main request flow looks like this:

```text
Browser request
    -> wiki/urls.py
    -> encyclopedia/urls.py
    -> encyclopedia/views.py
    -> encyclopedia/util.py
    -> template
    -> HTML response
```

Entries are stored as `.md` files in the `entries/` folder. For example:

```text
entries/Python.md
entries/Django.md
entries/HTML.md
```

When a user visits `/wiki/Python`, Django looks for the matching Markdown file, converts it to HTML, and displays it using a template.

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install django markdown2
```

Run migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

## Environment Variables

For local development, the project uses a fallback Django secret key.

For a real deployment, set:

```bash
export DJANGO_SECRET_KEY="your-secret-key"
```

## Notes

The SQLite database file `db.sqlite3` is ignored because it is local generated data.

The virtual environment folder `.venv/` is also ignored and should not be committed to GitHub.
