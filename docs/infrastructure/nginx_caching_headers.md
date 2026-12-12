## Nginx Cache Header Standards
Apply these settings to improve hit rates and debugging:

```nginx
proxy_cache_valid 200 60m;
proxy_cache_use_stale error timeout updating http_500;
proxy_cache_revalidate on;
proxy_cache_lock on;
proxy_ignore_headers Cache-Control;
add_header X-Cache-Status $upstream_cache_status;
proxy_hide_header Set-Cookie;
```
