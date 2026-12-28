FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask gunicorn "pymysql[rsa]"
COPY app.py RESPONSE_DELAY ./
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "--workers", "2", "--threads", "16", "app:app"]
