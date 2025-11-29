FROM ubuntu:latest
RUN apt-get update && apt-get upgrade && apt-get install python3 pipx -y
RUN pipx install poetry

ENV PATH="/root/.local/bin:$PATH"

WORKDIR /app
COPY pyproject.toml poetry.lock ./
RUN poetry install --no-root

COPY . .
CMD ["poetry", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]


