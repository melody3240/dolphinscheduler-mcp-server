FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml README.md LICENSE ./
COPY src ./src

RUN pip install --no-cache-dir -e . \
    && useradd --create-home --shell /usr/sbin/nologin appuser \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 8089

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import socket,sys; s=socket.socket(); r=s.connect_ex(('127.0.0.1',8089)); s.close(); sys.exit(r)"

ENTRYPOINT ["dolphinscheduler-mcp-server"]
CMD ["--transport", "http", "--host", "0.0.0.0", "--port", "8089"]
