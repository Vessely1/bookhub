# BookHub - Online Bookstore API

## Project Description
BookHub is a modern online bookstore platform that allows users to browse, search, and purchase books. The platform provides comprehensive book catalog with advanced filtering, user authentication, shopping cart functionality, and order management.

## API Endpoints Documentation

### Authentication Endpoints

#### Register New User
- **Endpoint:** `POST /api/auth/register/`
- **Description:** Creates a new user account
- **Request Body:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "first_name": "John",
  "last_name": "Doe"
}
```
- **Response:** `201 Created`
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe"
}
```

#### User Login
- **Endpoint:** `POST /api/auth/login/`
- **Description:** Authenticates user and returns token
- **Request Body:**
```json
{
  "username": "john_doe",
  "password": "securepassword123"
}
```
- **Response:** `200 OK`
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user_id": 1
}
```

#### Get User Profile
- **Endpoint:** `GET /api/auth/profile/`
- **Description:** Retrieves authenticated user's profile
- **Headers:** `Authorization: Token {token}`
- **Response:** `200 OK`
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "date_joined": "2024-01-15T10:30:00Z"
}
```

#### Update User Profile
- **Endpoint:** `PUT /api/auth/profile/`
- **Description:** Updates user profile information
- **Headers:** `Authorization: Token {token}`
- **Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Smith",
  "email": "john.smith@example.com"
}
```
- **Response:** `200 OK` (returns updated profile)

### Books Endpoints

#### Get All Books
- **Endpoint:** `GET /api/books/`
- **Description:** Retrieves list of books with filtering and sorting
- **Query Parameters:**
  - `search` (optional): Search in title/author names
  - `genre` (optional): Filter by genre ID
  - `publisher` (optional): Filter by publisher ID
  - `author` (optional): Filter by author ID
  - `sort` (optional): `price_asc`, `price_desc`, `title_asc`, `title_desc`
  - `page` (optional): Page number for pagination
- **Response:** `200 OK`
```json
{
  "count": 150,
  "next": "http://api.bookhub.com/api/books/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "The Great Gatsby",
      "author": {
        "id": 1,
        "name": "F. Scott Fitzgerald"
      },
      "publisher": {
        "id": 1,
        "name": "Scribner"
      },
      "genre": {
        "id": 1,
        "name": "Fiction"
      },
      "price": 12.99,
      "cover_image": "http://example.com/covers/great-gatsby.jpg",
      "description": "A classic novel...",
      "publication_date": "1925-04-10"
    }
  ]
}
```

#### Get Book Details
- **Endpoint:** `GET /api/books/{id}/`
- **Description:** Retrieves detailed information about a specific book
- **Response:** `200 OK`
```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": {
    "id": 1,
    "name": "F. Scott Fitzgerald",
    "bio": "American novelist...",
    "birth_date": "1896-09-24"
  },
  "publisher": {
    "id": 1,
    "name": "Scribner",
    "contact_info": "New York, USA"
  },
  "genre": {
    "id": 1,
    "name": "Fiction"
  },
  "price": 12.99,
  "isbn": "978-0-7432-7356-5",
  "description": "A classic novel...",
  "publication_date": "1925-04-10",
  "cover_image": "http://example.com/covers/great-gatsby.jpg",
  "pages": 180,
  "language": "English"
}
```

#### Create New Book (Admin)
- **Endpoint:** `POST /api/books/`
- **Description:** Adds a new book to the catalog (admin only)
- **Request Body:**
```json
{
  "title": "New Book Title",
  "author_id": 1,
  "publisher_id": 1,
  "genre_id": 1,
  "price": 15.99,
  "isbn": "978-0-1234-5678-9",
  "description": "Book description...",
  "publication_date": "2024-01-01",
  "pages": 300,
  "language": "English"
}
```
- **Response:** `201 Created` (returns created book object)

#### Update Book (Admin)
- **Endpoint:** `PUT /api/books/{id}/`
- **Description:** Updates book information (admin only)
- **Request Body:** (same as POST, partial updates allowed)
- **Response:** `200 OK` (returns updated book)

#### Delete Book (Admin)
- **Endpoint:** `DELETE /api/books/{id}/`
- **Description:** Removes book from catalog (admin only)
- **Response:** `204 No Content`

### Authors Endpoints

#### Get All Authors
- **Endpoint:** `GET /api/authors/`
- **Description:** Retrieves list of all authors
- **Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "F. Scott Fitzgerald",
    "bio": "American novelist...",
    "birth_date": "1896-09-24",
    "books_count": 5
  }
]
```

#### Get Author Details
- **Endpoint:** `GET /api/authors/{id}/`
- **Description:** Retrieves author details with their books
- **Response:** `200 OK`
```json
{
  "id": 1,
  "name": "F. Scott Fitzgerald",
  "bio": "American novelist...",
  "birth_date": "1896-09-24",
  "books": [
    {
      "id": 1,
      "title": "The Great Gatsby",
      "price": 12.99,
      "cover_image": "http://example.com/covers/great-gatsby.jpg"
    }
  ]
}
```

### Publishers Endpoints

#### Get All Publishers
- **Endpoint:** `GET /api/publishers/`
- **Description:** Retrieves list of all publishers
- **Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Scribner",
    "contact_info": "New York, USA",
    "books_count": 50
  }
]
```

#### Get Publisher Details
- **Endpoint:** `GET /api/publishers/{id}/`
- **Description:** Retrieves publisher details with their books
- **Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Scribner",
  "contact_info": "New York, USA",
  "books": [
    {
      "id": 1,
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald",
      "price": 12.99
    }
  ]
}
```

### Cart Endpoints

#### Get Cart Items
- **Endpoint:** `GET /api/cart/`
- **Description:** Retrieves user's shopping cart items
- **Headers:** `Authorization: Token {token}`
- **Response:** `200 OK`
```json
{
  "items": [
    {
      "id": 1,
      "book": {
        "id": 1,
        "title": "The Great Gatsby",
        "price": 12.99,
        "cover_image": "http://example.com/covers/great-gatsby.jpg"
      },
      "quantity": 2,
      "total_price": 25.98
    }
  ],
  "cart_total": 25.98
}
```

#### Add to Cart
- **Endpoint:** `POST /api/cart/add/`
- **Description:** Adds a book to user's shopping cart
- **Headers:** `Authorization: Token {token}`
- **Request Body:**
```json
{
  "book_id": 1,
  "quantity": 1
}
```
- **Response:** `201 Created` (returns updated cart)

#### Remove from Cart
- **Endpoint:** `POST /api/cart/remove/`
- **Description:** Removes a book from user's shopping cart
- **Headers:** `Authorization: Token {token}`
- **Request Body:**
```json
{
  "book_id": 1
}
```
- **Response:** `200 OK` (returns updated cart)

### Orders Endpoints

#### Get Order History
- **Endpoint:** `GET /api/orders/`
- **Description:** Retrieves user's order history
- **Headers:** `Authorization: Token {token}`
- **Response:** `200 OK`
```json
[
  {
    "id": 1,
    "order_date": "2024-01-20T14:30:00Z",
    "status": "completed",
    "total_amount": 38.97,
    "items": [
      {
        "book_title": "The Great Gatsby",
        "quantity": 1,
        "price": 12.99
      }
    ]
  }
]
```

#### Create Order
- **Endpoint:** `POST /api/orders/`
- **Description:** Creates a new order from user's cart
- **Headers:** `Authorization: Token {token}`
- **Response:** `201 Created`
```json
{
  "id": 1,
  "order_date": "2024-01-20T14:30:00Z",
  "status": "pending",
  "total_amount": 38.97,
  "items": [
    {
      "book_title": "The Great Gatsby",
      "quantity": 1,
      "price": 12.99
    }
  ]
}
```

### About Endpoint

#### Get About Page
- **Endpoint:** `GET /api/about/`
- **Description:** Retrieves "About Us" page content
- **Response:** `200 OK`
```json
{
  "title": "About BookHub",
  "content": "BookHub is your premier online bookstore...",
  "contact_email": "contact@bookhub.com",
  "phone": "+1-234-567-8900",
  "address": "123 Book Street, Literature City",
  "delivery_info": "Free delivery for orders over $50...",
  "return_policy": "30-day return policy..."
}
```

## Database Schema

![Database Schema](database_schema.png)

### Tables Overview:
- **Users** - User accounts and authentication
- **Authors** - Book authors with biographies  
- **Publishers** - Publishing companies
- **Genres** - Book categories and genres
- **Books** - Main book catalog with details
- **Cart** - Shopping cart items for users
- **Orders** - Order headers and status
- **OrderItems** - Individual books in each order

## Technology Stack
- **Backend:** Django REST Framework
- **Database:** SQLite (development), PostgreSQL (production)
- **Authentication:** Token-based authentication
- **Documentation:** OpenAPI/Swagger