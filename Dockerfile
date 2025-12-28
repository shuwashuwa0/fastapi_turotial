FROM debian:bookworm-slim
COPY --from=ghcr.io/astral-sh/uv:0.9.18 /uv /uvx /bin/

WORKDIR /fastapi_tutorial

COPY pyproject.toml uv.lock /fastapi_tutorial/

RUN apt-get update && apt-get install -y ca-certificates build-essential && \
    uv sync --frozen --no-install-project

COPY . /fastapi_tutorial
RUN uv sync --frozen

CMD ["uv", "run", "fastapi", "run", "./app/main.py", "--port", "8000"]