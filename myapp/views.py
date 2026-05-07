from django.shortcuts import render, get_object_or_404, redirect
from .models import Book, Author


def book_list(request):
    """Shows all books in the library."""
    books = Book.objects.select_related('author').all()
    return render(request, 'myapp/book_list.html', {'books': books})


def book_detail(request, pk):
    """Shows details for a single book."""
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'myapp/book_detail.html', {'book': book})


def add_book(request):
    """Handles adding a new book via a simple POST form."""
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        author_id = request.POST.get('author_id', '')
        year = request.POST.get('year_published', '')

        if title and author_id and year:
            author = get_object_or_404(Author, pk=author_id)
            Book.objects.create(title=title, author=author, year_published=int(year))
            return redirect('book_list')

    authors = Author.objects.all()
    return render(request, 'myapp/add_book.html', {'authors': authors})
