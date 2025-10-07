from rest_framework import serializers
from .models import Author, Publisher, Genre, Book


class AuthorSerializer(serializers.ModelSerializer):
    books_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Author
        fields = ("id", "name", "bio", "books_count")


class PublisherSerializer(serializers.ModelSerializer):
    books_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Publisher
        fields = ("id", "name", "contact_info", "books_count")


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ("id", "name")


class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    publisher = PublisherSerializer(read_only=True)
    genre = GenreSerializer(read_only=True)

    author_id = serializers.PrimaryKeyRelatedField(
        source="author", queryset=Author.objects.all(), write_only=True
    )
    publisher_id = serializers.PrimaryKeyRelatedField(
        source="publisher", queryset=Publisher.objects.all(), write_only=True
    )
    genre_id = serializers.PrimaryKeyRelatedField(
        source="genre", queryset=Genre.objects.all(), write_only=True, allow_null=True
    )

    class Meta:
        model = Book
        fields = (
            "id", "title", "author", "publisher", "genre",
            "price", "description", "publication_date", "isbn", "cover_image",
            "author_id", "publisher_id", "genre_id",
        )
