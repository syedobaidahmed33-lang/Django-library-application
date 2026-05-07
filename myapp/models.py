from django.db import models


class Author(models.Model):
    """Represents an author of books."""
    name = models.CharField(max_length=200)
    birth_year = models.IntegerField()

    def __str__(self):
        return self.name

    def is_classic_author(self):
        """Returns True if the author was born before 1900."""
        return self.birth_year < 1900


class Book(models.Model):
    """Represents a book in the library."""
    title = models.CharField(max_length=300)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    year_published = models.IntegerField()
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def age(self):
        """Returns how many years ago the book was published (from 2025)."""
        return 2025 - self.year_published
