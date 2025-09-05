from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Q
from django.urls import reverse_lazy
from .models import Book, Review
from .forms import SearchForm, ReviewForm, UserRegistrationForm

class BookListView(ListView):
    model = Book
    template_name = 'reviews/book_list.html'
    context_object_name = 'books'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('query')
        if query:
            queryset = queryset.filter(Q(title__icontains=query) | Q(author__icontains=query))
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = SearchForm(self.request.GET or None)
        return context

class BookDetailView(DetailView):
    model = Book
    template_name = 'reviews/book_detail.html'
    context_object_name = 'book'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['review_form'] = ReviewForm()
        context['reviews'] = self.object.review_set.all().order_by('-created_at')
        return context

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.book = get_object_or_404(Book, pk=self.kwargs['book_id'])
        messages.success(self.request, 'Your review has been added successfully!')
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('book_detail', kwargs={'pk': self.kwargs['book_id']})

class ReviewUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'
    
    def form_valid(self, form):
        messages.success(self.request, 'Your review has been updated successfully!')
        return super().form_valid(form)
    
    def test_func(self):
        review = self.get_object()
        return review.user == self.request.user or self.request.user.is_staff
    
    def get_success_url(self):
        return reverse_lazy('book_detail', kwargs={'pk': self.object.book.pk})

class ReviewDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Review
    template_name = 'reviews/review_confirm_delete.html'
    
    def test_func(self):
        review = self.get_object()
        return review.user == self.request.user or self.request.user.is_staff
    
    def get_success_url(self):
        messages.success(self.request, 'Review deleted successfully!')
        return reverse_lazy('book_detail', kwargs={'pk': self.object.book.pk})

def search_books(request):
    form = SearchForm(request.GET or None)
    books = Book.objects.all()
    
    if form.is_valid() and form.cleaned_data['query']:
        query = form.cleaned_data['query']
        books = books.filter(Q(title__icontains=query) | Q(author__icontains=query))
    
    context = {
        'books': books,
        'search_form': form,
    }
    return render(request, 'reviews/search.html', context)

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('book_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'reviews/register.html', {'form': form})

def custom_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')