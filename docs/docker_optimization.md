### Docker Multi-Stage Optimization
To minimize image size, separate build environments from runtime:
1. **Builder Stage**: Install build-only dependencies (e.g., compilers).
2. **Final Stage**: Use a minimal base image like `python:3.11-slim`.
3. **Transfer**: Copy only necessary artifacts from the builder.

```dockerfile
FROM python:3.11-slim AS builder
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH
```
