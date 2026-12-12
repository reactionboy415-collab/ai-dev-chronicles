### Async HTTP Client Persistence
Reusing a single client instance is critical for performance and resource management.

```python
import httpx

# Efficient pattern: Pass the client as a dependency
async def get_user_data(user_id: int, client: httpx.AsyncClient):
    response = await client.get(f"https://api.example.com/users/{user_id}")
    response.raise_for_status()
    return response.json()

# Lifecycle management
async with httpx.AsyncClient() as client:
    data = await get_user_data(123, client)
```
