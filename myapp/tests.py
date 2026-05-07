import unittest
from django.test import TestCase, Client
from django.urls import reverse
from .models import Author, Book


# ============================================================
# PART 1: Plain Python Unit Tests (no Django needed)
# ============================================================

def calculate_book_age(year_published, current_year=2025):
    """Returns how old a book is. Raises ValueError for future years."""
    if year_published > current_year:
        raise ValueError("Year published cannot be in the future.")
    return current_year - year_published


def is_long_title(title):
    """Returns True if the title has more than 30 characters."""
    return len(title) > 30


class PythonUnitTests(unittest.TestCase):
    """
    These tests check plain Python functions — no database or Django needed.
    They use Python's built-in unittest module.
    """

    def test_book_age_normal(self):
        # A book published in 1990 should be 35 years old in 2025
        age = calculate_book_age(1990)
        self.assertEqual(age, 35)

    def test_book_age_recent(self):
        # A book published in 2020 should be 5 years old
        age = calculate_book_age(2020)
        self.assertEqual(age, 5)

    def test_book_age_future_raises_error(self):
        # A future year should raise a ValueError — this tests the failure case
        # This test is EXPECTED to detect bad input
        with self.assertRaises(ValueError):
            calculate_book_age(2099)

    def test_short_title_is_not_long(self):
        # A short title like "1984" should return False
        self.assertFalse(is_long_title("1984"))

    def test_long_title_is_detected(self):
        # A title with more than 30 characters should return True
        self.assertTrue(is_long_title("The Hitchhiker's Guide to the Galaxy"))


# ============================================================
# PART 2: Django Model Tests
# ============================================================

class AuthorModelTests(TestCase):
    """
    Tests for the Author model.
    Each test creates fresh data — Django resets the database between test methods.
    """

    def setUp(self):
        # setUp() runs BEFORE every single test method in this class.
        # This saves us from repeating object creation in every test.
        self.old_author = Author.objects.create(name="Jane Austen", birth_year=1775)
        self.modern_author = Author.objects.create(name="J.K. Rowling", birth_year=1965)

    def test_author_fields_saved_correctly(self):
        # Check that the name and birth_year are stored in the database correctly
        author = Author.objects.get(name="Jane Austen")
        self.assertEqual(author.name, "Jane Austen")
        self.assertEqual(author.birth_year, 1775)

    def test_is_classic_author_returns_true_for_old_author(self):
        # Jane Austen (born 1775) should be considered a classic author
        self.assertTrue(self.old_author.is_classic_author())

    def test_is_classic_author_returns_false_for_modern_author(self):
        # J.K. Rowling (born 1965) should NOT be a classic author
        self.assertFalse(self.modern_author.is_classic_author())


class BookModelTests(TestCase):
    """
    Tests for the Book model, including its ForeignKey relationship to Author.
    """

    def setUp(self):
        # Create an author and two books before each test
        self.author = Author.objects.create(name="George Orwell", birth_year=1903)
        self.book1 = Book.objects.create(
            title="1984",
            author=self.author,
            year_published=1949,
            available=True
        )
        self.book2 = Book.objects.create(
            title="Animal Farm",
            author=self.author,
            year_published=1945,
            available=False
        )

    def test_book_fields_saved_correctly(self):
        # Verify that the book's title, year, and availability are stored correctly
        book = Book.objects.get(title="1984")
        self.assertEqual(book.title, "1984")
        self.assertEqual(book.year_published, 1949)
        self.assertTrue(book.available)

    def test_book_age_method(self):
        # The age() method should return 2025 - 1949 = 76
        self.assertEqual(self.book1.age(), 76)

    def test_foreignkey_relationship(self):
        # Both books should be linked to the same author via ForeignKey
        # We verify this by using the reverse relation (author.books)
        books_by_orwell = self.author.books.all()
        self.assertEqual(books_by_orwell.count(), 2)

    def test_book_str_returns_title(self):
        # The __str__ method should return the book title
        self.assertEqual(str(self.book1), "1984")


# ============================================================
# PART 3: Django View & Client Tests
# ============================================================

class BookViewTests(TestCase):
    """
    Tests for the views using Django's test Client.
    The Client simulates a browser making HTTP requests to our app.
    """

    def setUp(self):
        # Create sample data that the views will render
        self.author = Author.objects.create(name="F. Scott Fitzgerald", birth_year=1896)
        self.book = Book.objects.create(
            title="The Great Gatsby",
            author=self.author,
            year_published=1925,
            available=True
        )
        self.client = Client()

    def test_book_list_returns_200(self):
        # The book list page should load successfully with HTTP 200
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)

    def test_book_list_shows_book_title(self):
        # The book title "The Great Gatsby" should appear somewhere on the page
        response = self.client.get(reverse('book_list'))
        self.assertIn("The Great Gatsby", response.content.decode())

    def test_book_list_shows_author_name(self):
        # The author's name should also appear on the book list page
        response = self.client.get(reverse('book_list'))
        self.assertIn("Fitzgerald", response.content.decode())

    def test_book_detail_returns_200(self):
        # The detail page for a specific book should return 200
        response = self.client.get(reverse('book_detail', args=[self.book.pk]))
        self.assertEqual(response.status_code, 200)

    def test_add_book_get_returns_200(self):
        # A GET request to the add_book page should return 200 (shows the form)
        response = self.client.get(reverse('add_book'))
        self.assertEqual(response.status_code, 200)

    def test_add_book_post_redirects(self):
        # After a valid POST to add a book, the app should redirect to the book list
        response = self.client.post(reverse('add_book'), {
            'title': 'Tender Is the Night',
            'author_id': self.author.pk,
            'year_published': 1934,
        })
        # 302 means redirect — the form submission worked
        self.assertRedirects(response, reverse('book_list'))

    def test_nonexistent_book_returns_404(self):
        # Requesting a book that does not exist should return a 404 error
        response = self.client.get(reverse('book_detail', args=[9999]))
        self.assertEqual(response.status_code, 404)
