FROM python:3.14-slim
WORKDIR /app
COPY v2/app.py .
RUN pip install --no-cache-dir Flask
EXPOSE 3000
CMD ["python", "app.py"]