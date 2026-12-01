FROM docker.io/library/python:3-slim

WORKDIR /app
COPY app.py .

EXPOSE 8080
CMD ["python", "app.py"]
