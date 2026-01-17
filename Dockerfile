FROM python:3.11-slim
WORKDIR /app

# system deps for psycopg2
RUN apt-get update && apt-get install -y build-essential libpq-dev --no-install-recommends && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml .
COPY . /app

RUN pip install --upgrade pip
RUN pip install uv
RUN uv install

EXPOSE 8000
CMD ["uv", "run", "uvicorn", "boardgames.main:app", "--host", "0.0.0.0", "--port", "8000"]
