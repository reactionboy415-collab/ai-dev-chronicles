### Nginx Caching Header Configuration

Optimizing reverse proxy behavior requires specific header handling:

```nginx
# Report cache hit/miss status in response
add_header X-Cache-Status $upstream_cache_status;

# Define when to bypass the cache (e.g., Auth header)
proxy_cache_bypass $http_authorization;

# Standardize cache key for varied content
proxy_cache_key "$scheme$proxy_host$request_uri";
```
