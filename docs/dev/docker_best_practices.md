### Multi-Stage Build Optimization
To reduce image size, use a builder stage to compile dependencies:

```dockerfile
# Stage 1: Build
FROM python:3.11-slim AS builder
RUN pip install --user --no-cache-dir flask

# Stage 2: Production
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH
COPY . .
CMD ["python", "app.py"]
```
