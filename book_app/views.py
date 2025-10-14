from django.db.models import Count, Q
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404
import logging

from .models import Author, Publisher, Genre, Book
from .serializers import (
    AuthorSerializer,
    PublisherSerializer,
    GenreSerializer,
    BookSerializer,
)

logger = logging.getLogger(__name__)


def apply_book_filters(qs, request):
    search = request.GET.get("search")
    if search:
        qs = qs.filter(Q(title__icontains=search) | Q(author__name__icontains=search))
    if genre := request.GET.get("genre"):
        qs = qs.filter(genre_id=genre)
    if pub := request.GET.get("publisher"):
        qs = qs.filter(publisher_id=pub)
    if auth := request.GET.get("author"):
        qs = qs.filter(author_id=auth)

    sort = request.GET.get("sort")
    mapping = {
        "price_asc": "price",
        "price_desc": "-price",
        "title_asc": "title",
        "title_desc": "-title",
    }
    if sort in mapping:
        qs = qs.order_by(mapping[sort])
    return qs


class BookListCreate(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        qs = apply_book_filters(
            Book.objects.select_related("author", "publisher", "genre"), request
        )
        return Response(BookSerializer(qs, many=True).data)

    def post(self, request):
        ser = BookSerializer(data=request.data)
        if ser.is_valid():
            book = ser.save()
            logger.info("Book created id=%s title=%s", book.id, book.title)
            return Response(BookSerializer(book).data, status=status.HTTP_201_CREATED)
        logger.warning("Book create validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class BookDetail(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        return Response(BookSerializer(book).data)

    def put(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        ser = BookSerializer(book, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            logger.info("Book updated id=%s", book.id)
            return Response(BookSerializer(book).data)
        logger.warning("Book update validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        book.delete()
        logger.info("Book deleted id=%s", pk)
        return Response(status=status.HTTP_204_NO_CONTENT)


class AuthorListCreate(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        qs = Author.objects.annotate(books_count=Count("books"))
        return Response(AuthorSerializer(qs, many=True).data)

    def post(self, request):
        ser = AuthorSerializer(data=request.data)
        if ser.is_valid():
            a = ser.save()
            logger.info("Author created id=%s name=%s", a.id, a.name)
            return Response(ser.data, status=status.HTTP_201_CREATED)
        logger.warning("Author create validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class AuthorDetail(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk):
        a = get_object_or_404(
            Author.objects.annotate(books_count=Count("books")), pk=pk
        )
        return Response(AuthorSerializer(a).data)

    def put(self, request, pk):
        a = get_object_or_404(Author, pk=pk)
        ser = AuthorSerializer(a, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            logger.info("Author updated id=%s", a.id)
            return Response(ser.data)
        logger.warning("Author update validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        a = get_object_or_404(Author, pk=pk)
        if a.books.exists():
            return Response(
                {"detail": "Cannot delete author with existing books."},
                status=status.HTTP_409_CONFLICT,
            )
        a.delete()
        logger.info("Author deleted id=%s", pk)
        return Response(status=status.HTTP_204_NO_CONTENT)


class PublisherListCreate(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        qs = Publisher.objects.annotate(books_count=Count("books"))
        return Response(PublisherSerializer(qs, many=True).data)

    def post(self, request):
        ser = PublisherSerializer(data=request.data)
        if ser.is_valid():
            p = ser.save()
            logger.info("Publisher created id=%s name=%s", p.id, p.name)
            return Response(ser.data, status=status.HTTP_201_CREATED)
        logger.warning("Publisher create validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class PublisherDetail(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk):
        p = get_object_or_404(
            Publisher.objects.annotate(books_count=Count("books")), pk=pk
        )
        return Response(PublisherSerializer(p).data)

    def put(self, request, pk):
        p = get_object_or_404(Publisher, pk=pk)
        ser = PublisherSerializer(p, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            logger.info("Publisher updated id=%s", p.id)
            return Response(ser.data)
        logger.warning("Publisher update validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        p = get_object_or_404(Publisher, pk=pk)
        if p.books.exists():
            return Response(
                {"detail": "Cannot delete publisher with existing books."},
                status=status.HTTP_409_CONFLICT,
            )
        p.delete()
        logger.info("Publisher deleted id=%s", pk)
        return Response(status=status.HTTP_204_NO_CONTENT)


class GenreListCreate(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        return Response(GenreSerializer(Genre.objects.all(), many=True).data)

    def post(self, request):
        ser = GenreSerializer(data=request.data)
        if ser.is_valid():
            g = ser.save()
            logger.info("Genre created id=%s name=%s", g.id, g.name)
            return Response(ser.data, status=status.HTTP_201_CREATED)
        logger.warning("Genre create validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class GenreDetail(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, pk):
        g = get_object_or_404(Genre, pk=pk)
        return Response(GenreSerializer(g).data)

    def put(self, request, pk):
        g = get_object_or_404(Genre, pk=pk)
        ser = GenreSerializer(g, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            logger.info("Genre updated id=%s", g.id)
            return Response(ser.data)
        logger.warning("Genre update validation error: %s", ser.errors)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        g = get_object_or_404(Genre, pk=pk)
        if g.books.exists():
            return Response(
                {"detail": "Cannot delete genre with existing books."},
                status=status.HTTP_409_CONFLICT,
            )
        g.delete()
        logger.info("Genre deleted id=%s", pk)
        return Response(status=status.HTTP_204_NO_CONTENT)
