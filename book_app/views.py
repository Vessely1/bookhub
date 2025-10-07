from django.db.models import Count, Q
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Author, Publisher, Genre, Book
from .serializers import AuthorSerializer, PublisherSerializer, GenreSerializer, BookSerializer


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
    mapping = {"price_asc": "price", "price_desc": "-price", "title_asc": "title", "title_desc": "-title"}
    if sort in mapping:
        qs = qs.order_by(mapping[sort])
    return qs


class BookListCreate(APIView):
    def get(self, request):
        qs = apply_book_filters(Book.objects.select_related("author", "publisher", "genre"), request)
        return Response(BookSerializer(qs, many=True).data)

    def post(self, request):
        ser = BookSerializer(data=request.data)
        if ser.is_valid():
            book = ser.save()
            return Response(BookSerializer(book).data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class BookDetail(APIView):
    def get(self, request, pk):
        book = Book.objects.get(pk=pk)
        return Response(BookSerializer(book).data)

    def put(self, request, pk):
        book = Book.objects.get(pk=pk)
        ser = BookSerializer(book, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(BookSerializer(book).data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        Book.objects.filter(pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AuthorListCreate(APIView):
    def get(self, request):
        qs = Author.objects.annotate(books_count=Count("books"))
        return Response(AuthorSerializer(qs, many=True).data)

    def post(self, request):
        ser = AuthorSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class AuthorDetail(APIView):
    def get(self, request, pk):
        a = Author.objects.annotate(books_count=Count("books")).get(pk=pk)
        return Response(AuthorSerializer(a).data)

    def put(self, request, pk):
        a = Author.objects.get(pk=pk)
        ser = AuthorSerializer(a, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        a = Author.objects.get(pk=pk)
        if a.books.exists():
            return Response({"detail": "Cannot delete author with existing books."}, status=status.HTTP_409_CONFLICT)
        a.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class PublisherListCreate(APIView):
    def get(self, request):
        qs = Publisher.objects.annotate(books_count=Count("books"))
        return Response(PublisherSerializer(qs, many=True).data)

    def post(self, request):
        ser = PublisherSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class PublisherDetail(APIView):
    def get(self, request, pk):
        p = Publisher.objects.annotate(books_count=Count("books")).get(pk=pk)
        return Response(PublisherSerializer(p).data)

    def put(self, request, pk):
        p = Publisher.objects.get(pk=pk)
        ser = PublisherSerializer(p, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        p = Publisher.objects.get(pk=pk)
        if p.books.exists():
            return Response({"detail": "Cannot delete publisher with existing books."}, status=status.HTTP_409_CONFLICT)
        p.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class GenreListCreate(APIView):
    def get(self, request):
        return Response(GenreSerializer(Genre.objects.all(), many=True).data)

    def post(self, request):
        ser = GenreSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class GenreDetail(APIView):
    def get(self, request, pk):
        g = Genre.objects.get(pk=pk)
        return Response(GenreSerializer(g).data)

    def put(self, request, pk):
        g = Genre.objects.get(pk=pk)
        ser = GenreSerializer(g, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        g = Genre.objects.get(pk=pk)
        if g.books.exists():
            return Response({"detail": "Cannot delete genre with existing books."}, status=status.HTTP_409_CONFLICT)
        g.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
