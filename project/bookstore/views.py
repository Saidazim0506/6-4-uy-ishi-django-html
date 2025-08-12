from django.shortcuts import render
from .models import Genre, Book


# Create your views here.

def index(request):
    genres = Genre.objects.prefetch_related("books").all()
    books = Book.objects.select_related("genre").all()
    context = {
        "genres": genres,
        "books": books,
    }
    return render(request, "bookstore/index.html", context)