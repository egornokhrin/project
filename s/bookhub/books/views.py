from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Book, Review
from .forms import ReviewForm

def home(request):
    latest_books = Book.objects.order_by('-published_date')[:5]
    top_books = sorted(Book.objects.all(), key=lambda b: b.average_rating(), reverse=True)[:5]
    return render(request, 'books/home.html', {
        'latest_books': latest_books,
        'top_books': top_books,
    })

def book_list(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'books/book_list.html', {'books': books})

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    reviews = book.reviews.all().order_by('-created_at')
    user_review = None
    if request.user.is_authenticated:
        user_review = Review.objects.filter(book=book, user=request.user).first()
    return render(request, 'books/book_detail.html', {
        'book': book,
        'reviews': reviews,
        'user_review': user_review,
        'average_rating': book.average_rating(),
    })

@login_required
def add_review(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    review = Review.objects.filter(book=book, user=request.user).first()
    
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            messages.success(request, 'Ваш отзыв сохранён!')
            return redirect('book_detail', book_id=book.id)
    else:
        form = ReviewForm(instance=review)
    
    return render(request, 'books/review_form.html', {'form': form, 'book': book})


