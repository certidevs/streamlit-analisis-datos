# Imagen oficial de uv con Python sobre Debian
FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim

ENV PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

# Primero las dependencias: esta capa solo se rehace si cambia el lock
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project

# Después el código, sin datos ni secretos
COPY . .
RUN uv sync --locked

RUN useradd --create-home app
USER app

EXPOSE 8501
CMD ["streamlit", "run", "09-despliegue/05-docker-y-componentes/app.py", "--server.address=0.0.0.0", "--server.headless=true", "--browser.gatherUsageStats=false"]
