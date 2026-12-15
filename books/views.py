from django.shortcuts import render, redirect, get_object_or_404
from .models import Book

def book_list(request):
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    
    all_books = Book.objects.all()
    
    # Dashboard Statistics
    total_books = all_books.count()
    completed_books = all_books.filter(reading_status='Completed').count()
    reading_books = all_books.filter(reading_status='Reading').count()
    unread_books = all_books.filter(reading_status='Unread').count()
    
    # Search & Filter
    books = all_books
    if query:
        books = books.filter(title__icontains=query) | books.filter(author__icontains=query)
    if status:
        books = books.filter(reading_status=status)
        
    context = {
        'books': books,
        'total_books': total_books,
        'completed_books': completed_books,
        'reading_books': reading_books,
        'unread_books': unread_books,
        'query': query,
        'selected_status': status,
    }
    return render(request, 'books/list.html', context)

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/detail.html', {'book': book})

def book_add(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        genre = request.POST.get('genre')
        year = request.POST.get('publication_year')
        status = request.POST.get('reading_status')

        if not title or not author or not genre or not year:
            return render(request, 'books/form.html', {'error': 'All fields are required!', 'action': 'Add'})

        Book.objects.create(
            title=title, author=author, genre=genre, 
            publication_year=year, reading_status=status
        )
        return redirect('book_list')

    return render(request, 'books/form.html', {'action': 'Add'})

def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.genre = request.POST.get('genre')
        book.publication_year = request.POST.get('publication_year')
        book.reading_status = request.POST.get('reading_status')
        
        if not book.title or not book.author:
            return render(request, 'books/form.html', {'error': 'Title and Author are required!', 'book': book, 'action': 'Edit'})
            
        book.save()
        return redirect('book_detail', pk=book.pk)

    return render(request, 'books/form.html', {'book': book, 'action': 'Edit'})

def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'books/delete.html', {'book': book})