#!/usr/bin/env python3
"""
CLI OAuth2 Client

Demonstrates the OAuth2 Client Credentials flow for service-to-service authentication.
"""

import sys

import requests

# OAuth2 Configuration
OAUTH_SERVER = "http://localhost:8080/default"
CLIENT_ID = "cli-app"
CLIENT_SECRET = "cli-secret"


def request_access_token():
    """Request an access token using client credentials."""
    response = requests.post(
        f"{OAUTH_SERVER}/token",
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "scope": "openid profile",
        },
    )
    response.raise_for_status()
    return response.json()


def get_user_info(access_token):
    """Fetch user information using the access token."""
    response = requests.get(
        f"{OAUTH_SERVER}/userinfo",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    response.raise_for_status()
    return response.json()


def main():
    print("CLI OAuth2 Demo (Client Credentials)")
    print("=" * 40)

    # Request access token
    print("\n1. Requesting access token...")
    try:
        token_response = request_access_token()
    except requests.exceptions.RequestException as e:
        print(f"\n   Error: {e}")
        sys.exit(1)

    access_token = token_response["access_token"]
    expires_in = token_response.get("expires_in")
    print(f"   Received access token: {access_token[:20]}...")
    if expires_in:
        print(f"   Expires in {expires_in} seconds")

    # Fetch user info
    print("\n2. Fetching user info with access token...")
    user_info = get_user_info(access_token)

    print("\n" + "=" * 40)
    print("Authentication successful!")
    print("=" * 40)
    print("\nUser Info:")
    for key, value in user_info.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
