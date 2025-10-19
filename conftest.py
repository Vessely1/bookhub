import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken

from book_app.models import Author, Publisher, Genre, Book


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        username="tester",
        email="tester@example.com",
        password="pass12345",
        first_name="Test",
        last_name="User",
    )


@pytest.fixture
def auth_client(api_client, user):
    refresh = RefreshToken.for_user(user)
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {str(refresh.access_token)}")
    return api_client


@pytest.fixture
def author(db):
    return Author.objects.create(name="F. Scott Fitzgerald", bio="Author bio")


@pytest.fixture
def publisher(db):
    return Publisher.objects.create(name="Scribner", contact_info="NY, USA")


@pytest.fixture
def genre(db):
    return Genre.objects.create(name="Fiction")


@pytest.fixture
def book(db, author, publisher, genre):
    return Book.objects.create(
        title="The Great Gatsby",
        author=author,
        publisher=publisher,
        genre=genre,
        price=12.99,
        isbn="9780743273565",
        description="Classic novel",
        publication_date="1925-04-10",
        cover_image="https://example.com/gatsby.jpg",
    )
