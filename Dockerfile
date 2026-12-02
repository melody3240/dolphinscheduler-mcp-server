FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --no-cache-dir -e .

EXPOSE 8089

ENTRYPOINT ["ds-mcp"]
CMD ["--transport", "http", "--host", "0.0.0.0", "--port", "8089"]
