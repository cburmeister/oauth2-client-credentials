# oauth2-client-credentials

A minimal example of OAuth2 authentication for service-to-service communication.

## How It Works

```mermaid
sequenceDiagram
    participant CLI
    participant OAuth Server

    CLI->>OAuth Server: 1. POST /token with client_id + client_secret
    OAuth Server->>CLI: 2. Return access_token
    CLI->>OAuth Server: 3. Make authenticated API requests
```

## Prerequisites

- Docker
- Python 3.8+

## Quick Start

```bash
# Start the mock OAuth2 server
docker compose up -d

# Run the CLI
cd cli
pip install -r requirements.txt
python cli.py
```

No browser or user interaction required - the token is issued directly.

## Example Output

```
CLI OAuth2 Demo (Client Credentials)
========================================

1. Requesting access token...
   Received access token: eyJraWQiOiJkZWZhdWx0...
   Expires in 3600 seconds

2. Fetching user info with access token...

========================================
Authentication successful!
========================================

User Info:
  sub: cli-app
  azp: cli-app
  iss: http://localhost:8080/default
```

## The Code

The CLI (`cli/cli.py`) implements OAuth2 Client Credentials Grant (RFC 6749 Section 4.4):

1. **Request token directly**: POST to `/token` with `grant_type=client_credentials`
2. **Authenticate with credentials**: include `client_id` and `client_secret`
3. **Receive access token**: server validates credentials and returns token
4. **Make authenticated requests**: use access token to call protected APIs

## Security

- **Server-to-server only**: no user context, not for end-user authentication
- **Secret must be protected**: client_secret should never be exposed to browsers or end users
- **Use HTTPS**: always use TLS in production to protect credentials in transit
- **Short-lived tokens**: tokens should have limited lifetime

## Tests

```bash
cd cli && pytest tests/ -v
```

## Using with Real Providers

Providers supporting Client Credentials Grant:

| Provider | Documentation |
|----------|---------------|
| Auth0 | [Client Credentials Flow](https://auth0.com/docs/get-started/authentication-and-authorization-flow/client-credentials-flow) |
| Okta | [Client Credentials Flow](https://developer.okta.com/docs/guides/implement-grant-type/clientcreds/main/) |
| Azure AD | [Client Credentials Grant](https://learn.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-client-creds-grant-flow) |

To use with a real provider:

1. Register your application with the provider (as a "machine-to-machine" or "service" app)
2. Obtain the client_id and client_secret
3. Update `OAUTH_SERVER`, `CLIENT_ID`, and `CLIENT_SECRET` in `cli.py`
4. Add any required scopes

## When to Use Client Credentials

Use this flow when:

- Your application is a backend service, daemon, or script
- No user interaction is possible or needed
- The application acts on its own behalf, not on behalf of a user
- You need service-to-service authentication (e.g., microservices)

**Do NOT use** when:

- You need to act on behalf of a specific user
- The credentials would be exposed to end users (use PKCE instead)
- You're building a user-facing application
