FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 && rm -rf /var/lib/apt/lists/*
COPY --from=ghcr.io/astral-sh/uv:0.11 /uv /bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-dev --no-install-project --no-cache
COPY retards ./retards
COPY service ./service
RUN useradd --system api
USER api
EXPOSE 8000
CMD ["/app/.venv/bin/uvicorn", "retards.api:app", "--host", "0.0.0.0", "--port", "8000"]
