# SearXNG with Async AI

Modified SearXNG that loads AI responses asynchronously after page load, preventing slow AI responses from blocking search results.

## Features

- **Async AI Loading**: AI responses load after search results are displayed
- **Spinner Animation**: Visual feedback while AI is processing
- **HTML Formatted Responses**: AI responses render with proper HTML formatting (lists, bold, links, etc.)
- **Non-Blocking**: Search results appear instantly without waiting for AI

## Architecture

- **searxng**: Main SearXNG search engine (internal port 8081)
- **nginx**: Reverse proxy listening on port 8181, injects async JavaScript
- **ai-service**: Python service that proxies requests to Cloudflare AI Workers

## Quick Start

1. Clone this repo
2. Copy `searxng/` settings from your existing installation (or use default)
3. Update `docker-compose.yaml` with your Cloudflare AI credentials
4. Run: `docker compose up -d`

## Setup

### 1. Configure Cloudflare AI

Edit `async-ai-server.py` and update:
```python
CF_ACCOUNT_ID = 'your-account-id'
CF_AI_API = 'your-api-key'
CF_AI_GATEWAY = 'your-gateway-name'
CF_AI_MODEL = 'your-model-name'
```

### 2. Configure SearXNG

Copy your existing `settings.yml` to `searxng/` directory, or let SearXNG generate a default one.

Disable the cloudflareai engine in `settings.yml`:
```yaml
- name: cloudflareai
  engine: cloudflareai
  disabled: true  # Prevents blocking page load
```

### 3. Start Services

```bash
docker compose up -d
```

Access at: **http://localhost:8181**

## Files

- `docker-compose.yaml` - Service definitions
- `nginx/nginx.conf` - Reverse proxy config with script injection
- `nginx/async-ai.js` - Client-side JavaScript for async loading
- `async-ai-server.py` - AI proxy service

## How It Works

1. User searches → results load instantly (AI engine disabled in main search)
2. JavaScript injected by nginx fetches AI response from `/api/ai-query`
3. Spinner shows while loading
4. AI response appears in sidebar with proper HTML formatting

## Original SearXNG

Based on [SearXNG](https://github.com/searxng/searxng) - Privacy-respecting, open metasearch engine.
