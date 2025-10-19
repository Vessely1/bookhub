import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestAuthorsAPI:
    def test_delete_author_with_books_conflict(self, auth_client, author, book):
        res = auth_client.delete(f"/api/authors/{author.id}/")
        assert res.status_code == 409
        assert "Cannot delete author" in res.data.get("detail", "")

    def test_delete_author_ok_when_no_books(self, auth_client, author):
        res = auth_client.delete(f"/api/authors/{author.id}/")
        assert res.status_code in (204, 200)
