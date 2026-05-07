# Library Django Application — Test Suite

## What Application Was Tested

This project is a simple **Library Management** Django application. It allows users to view a list of books, see details about individual books, and add new books. Each book is linked to an Author via a ForeignKey relationship.

## What the Tests Cover

The test suite (`myapp/tests.py`) is divided into three parts:

1. **Python Unit Tests** — Tests a standalone `calculate_book_age()` helper function using `assertEqual`, `assertTrue`, `assertFalse`, and `assertRaises`. Includes an intentional failure test for a bad input (a future year) to show what failure looks like.

2. **Django Model Tests** — Creates `Author` and `Book` model instances and verifies that fields are saved correctly, model methods return the right values, and the ForeignKey relationship between books and authors works properly.

3. **Django View & Client Tests** — Uses Django's built-in `Client` to simulate browser requests. Checks HTTP status codes (200, 404), verifies that book titles and author names appear in page content, and confirms that submitting the add-book form redirects correctly to the book list.

## GitHub Actions Workflow

The workflow file is located at `.github/workflows/django.yml`.

**What it does:** Every time code is pushed to the repository, GitHub automatically spins up an Ubuntu environment, installs Python 3.11, installs dependencies from `requirements.txt`, and runs `python manage.py test` to execute the full test suite.

**When it runs:** On every `git push` to any branch.

## How to Run Tests Locally

```bash
pip install -r requirements.txt
python manage.py test
```

## Project Structure

```
myproject/
├── .github/
│   └── workflows/
│       └── django.yml        # CI workflow — runs tests on every push
├── myproject/
│   ├── settings.py
│   └── urls.py
├── myapp/
│   ├── models.py             # Author and Book models
│   ├── views.py              # book_list, book_detail, add_book views
│   ├── urls.py
│   └── tests.py              # Full test suite (15 tests)
├── requirements.txt
├── manage.py
└── README.md
```
