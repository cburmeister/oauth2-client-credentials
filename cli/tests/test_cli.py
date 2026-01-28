"""Tests for the CLI OAuth2 client (Client Credentials)."""

from unittest.mock import patch

import pytest

from cli import (
    request_access_token,
    get_user_info,
)


class TestAccessToken:
    """Tests for access token request."""

    @patch("cli.requests.post")
    def test_requests_access_token(self, mock_post):
        mock_post.return_value.json.return_value = {
            "access_token": "token123",
            "token_type": "Bearer",
            "expires_in": 3600,
        }

        result = request_access_token()

        assert result["access_token"] == "token123"
        assert result["expires_in"] == 3600
        mock_post.assert_called_once()

    @patch("cli.requests.post")
    def test_sends_correct_grant_type(self, mock_post):
        mock_post.return_value.json.return_value = {"access_token": "token"}

        request_access_token()

        call_data = mock_post.call_args[1]["data"]
        assert call_data["grant_type"] == "client_credentials"

    @patch("cli.requests.post")
    def test_sends_client_credentials(self, mock_post):
        mock_post.return_value.json.return_value = {"access_token": "token"}

        request_access_token()

        call_data = mock_post.call_args[1]["data"]
        assert call_data["client_id"] == "cli-app"
        assert call_data["client_secret"] == "cli-secret"

    @patch("cli.requests.post")
    def test_sends_scope(self, mock_post):
        mock_post.return_value.json.return_value = {"access_token": "token"}

        request_access_token()

        call_data = mock_post.call_args[1]["data"]
        assert call_data["scope"] == "openid profile"

    @patch("cli.requests.post")
    def test_raises_on_http_error(self, mock_post):
        mock_post.return_value.raise_for_status.side_effect = Exception("HTTP Error")

        with pytest.raises(Exception):
            request_access_token()


class TestUserInfo:
    """Tests for user info retrieval."""

    @patch("cli.requests.get")
    def test_fetches_user_info(self, mock_get):
        mock_get.return_value.json.return_value = {"sub": "user123", "name": "Test"}

        result = get_user_info("token123")

        assert result["sub"] == "user123"
        mock_get.assert_called_once()
        assert "Bearer token123" in mock_get.call_args[1]["headers"]["Authorization"]
