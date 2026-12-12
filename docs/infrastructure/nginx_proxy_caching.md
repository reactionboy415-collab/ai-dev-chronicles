# Nginx Caching Header Configuration

To optimize edge performance, configure the following directives in your server block:

```nginx
# Enable cache status tracking in response headers
add_header X-Cache-Status $upstream_cache_status;

# Handle upstream Cache-Control headers
proxy_ignore_headers Cache-Control Expires Set-Cookie;
proxy_hide_header Set-Cookie;

# Define default TTL for successful responses
proxy_cache_valid 200 302 10m;
proxy_cache_use_stale error timeout updating http_500;
```
