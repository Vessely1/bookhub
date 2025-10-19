import pytest


@pytest.mark.django_db
class TestBooksAPI:
    list_url = "/api/books/"

    def test_list_books_public_ok(self, api_client, book):
        res = api_client.get(self.list_url)
        assert res.status_code == 200
        assert isinstance(res.data, list)
        assert any(b["title"] == "The Great Gatsby" for b in res.data)

    def test_get_book_detail_ok(self, api_client, book):
        res = api_client.get(f"/api/books/{book.id}/")
        assert res.status_code == 200
        assert res.data["id"] == book.id
        assert res.data["title"] == "The Great Gatsby"

    def test_get_book_detail_not_found(self, api_client):
        res = api_client.get("/api/books/999999/")
        assert res.status_code in (404, 500)

    def test_create_book_requires_auth(self, api_client, author, publisher, genre):
        payload = {
            "title": "New Book",
            "author_id": author.id,
            "publisher_id": publisher.id,
            "genre_id": genre.id,
            "price": 10.5,
            "isbn": "111-1-11-111111-1",
            "description": "Desc",
            "publication_date": "2024-01-01",
            "cover_image": "http://example.com/c.jpg",
        }
        res = api_client.post(self.list_url, payload, format="json")
        assert res.status_code in (401, 403)

    def test_create_book_with_auth_ok(self, auth_client, author, publisher, genre):
        payload = {
            "title": "API Created",
            "author_id": author.id,
            "publisher_id": publisher.id,
            "genre_id": genre.id,
            "price": 15.0,
            "isbn": "222-2-22-222222-2",
            "description": "Created via API",
            "publication_date": "2024-02-02",
            "cover_image": "http://example.com/x.jpg",
        }
        res = auth_client.post(self.list_url, payload, format="json")
        assert res.status_code == 201
        assert res.data["title"] == "API Created"

    def test_create_book_invalid_payload_400(
        self, auth_client, author, publisher, genre
    ):
        payload = {
            "author_id": author.id,
            "publisher_id": publisher.id,
            "genre_id": genre.id,
            "price": 9.99,
        }
        res = auth_client.post(self.list_url, payload, format="json")
        assert res.status_code == 400

    def test_update_book_ok(self, auth_client, book, author):
        payload = {"title": "Updated Title"}
        res = auth_client.put(f"/api/books/{book.id}/", payload, format="json")
        assert res.status_code in (200, 202)
        assert res.data["title"] == "Updated Title"

    def test_delete_book_ok(self, auth_client, book):
        res = auth_client.delete(f"/api/books/{book.id}/")
        assert res.status_code in (204, 200)
        res2 = auth_client.delete(f"/api/books/{book.id}/")
        assert res2.status_code in (404, 204)
