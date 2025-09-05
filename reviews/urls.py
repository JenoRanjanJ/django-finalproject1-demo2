from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.BookListView.as_view(), name='book_list'),
    path('book/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('book/<int:book_id>/review/add/', views.ReviewCreateView.as_view(), name='add_review'),
    path('review/<int:pk>/edit/', views.ReviewUpdateView.as_view(), name='edit_review'),
    path('review/<int:pk>/delete/', views.ReviewDeleteView.as_view(), name='delete_review'),
    path('search/', views.search_books, name='search_books'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='reviews/login.html'), name='login'),
    path('logout/', views.custom_logout, name='logout'),
]