FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY summarize.py .

# APIキーはイメージに入れない。実行時に compose の env_file で渡す。
CMD ["python", "summarize.py", "samples/sample.txt"]
