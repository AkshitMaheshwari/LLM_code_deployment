# === Builder stage ===
FROM python:3.12-slim AS builder

# Install uv + uvx into PATH
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Install dependencies (locked, not editable)
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project --no-editable

# Copy project source into builder
ADD . /app

ENV UV_LINK_MODE=copy

# Final sync (dependencies + project, no editable mode)
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-editable


# === Runtime stage ===
FROM python:3.12-slim

# Copy uv + uvx to runtime as well
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
ENV UV_LINK_MODE=copy

# Copy venv + app code
COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app /app

EXPOSE 8000

ENV FLASK_APP=app.py
# Default command: run Streamlit app
CMD ["/app/.venv/bin/flask", "run", "--host=0.0.0.0", "--port=8000"]