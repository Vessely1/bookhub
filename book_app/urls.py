from django.urls import path
from . import views

urlpatterns = [
    path("books/", views.BookListCreate.as_view()),
    path("books/<int:pk>/", views.BookDetail.as_view()),
    path("authors/", views.AuthorListCreate.as_view()),
    path("authors/<int:pk>/", views.AuthorDetail.as_view()),
    path("publishers/", views.PublisherListCreate.as_view()),
    path("publishers/<int:pk>/", views.PublisherDetail.as_view()),
    path("genres/", views.GenreListCreate.as_view()),
    path("genres/<int:pk>/", views.GenreDetail.as_view()),
]
