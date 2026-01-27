"""
Test data module for data-driven testing.
Centralizes test data management.
"""


class PostsTestData:
    """Test data for posts API tests"""

    VALID_POST = {
        "userId": 1,
        "title": "Test Post Title",
        "body": "This is a test post body with some content."
    }

    UPDATED_POST = {
        "userId": 1,
        "id": 1,
        "title": "Updated Post Title",
        "body": "This is an updated post body."
    }

    INVALID_POST = {
        "userId": "invalid",  # Should be integer
        "title": "",  # Empty title
    }


class UsersTestData:
    """Test data for users API tests"""

    VALID_USER = {
        "name": "John Doe",
        "username": "johndoe",
        "email": "john@example.com",
        "address": {
            "street": "Kulas Light",
            "suite": "Apt. 556",
            "city": "Gwenborough",
            "zipcode": "92998-3874"
        },
        "phone": "1-770-736-8031",
        "website": "hildegard.org"
    }

    REQUIRED_USER_FIELDS = ["id", "name", "username", "email"]


class CommentsTestData:
    """Test data for comments API tests"""

    VALID_COMMENT = {
        "postId": 1,
        "name": "Test Comment",
        "email": "test@example.com",
        "body": "This is a test comment body."
    }

    REQUIRED_COMMENT_FIELDS = ["postId", "id", "name", "email", "body"]