FROM python:3.12-slim
WORKDIR /app
COPY analyzer.py .
ENTRYPOINT ["python", "analyzer.py"]