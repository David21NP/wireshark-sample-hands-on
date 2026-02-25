FROM python:3.11-slim
WORKDIR /app
RUN pip install pyftpdlib
COPY secret.txt .
EXPOSE 2121
CMD ["python", "-m", "pyftpdlib", "-w", "--user=test", "--password=test", "--interface=0.0.0.0", "--port=2121", "--directory=/app"]
