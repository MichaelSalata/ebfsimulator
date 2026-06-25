## ------------------------------- Builder Stage ------------------------------ ##
FROM python:3.11-bookworm AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/root/.local/bin:$PATH"

RUN apt-get update && apt-get install --no-install-recommends -y \
        build-essential \
        curl && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Install uv for lockfile-driven dependency sync.
ADD https://astral.sh/uv/install.sh /install.sh
RUN chmod 755 /install.sh && /install.sh && rm /install.sh

WORKDIR /app

# Install dependencies from project metadata/lock first for better layer caching.
COPY DashApp/pyproject.toml DashApp/uv.lock ./
RUN uv sync --frozen --no-dev

# Copy runtime files needed by Dash and model data loading.
COPY DashApp /app/DashApp
COPY Data /app/Data


## ------------------------------- Runtime Stage ------------------------------ ##
FROM python:3.11-slim-bookworm AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app/DashApp /app/DashApp
COPY --from=builder /app/Data /app/Data

WORKDIR /app/DashApp

EXPOSE 8080

CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-8080} --workers 1 --threads 4 --timeout 180 DashAppMain:server"]