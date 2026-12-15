FROM python:3.11-slim-bookworm
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg aria2 ca-certificates wget unzip build-essential cmake \
    && rm -rf /var/lib/apt/lists/*
# Build the optional media tool from its upstream release.
RUN wget -q https://github.com/axiomatic-systems/Bento4/archive/v1.6.0-639.zip \
    && unzip -q v1.6.0-639.zip \
    && cmake -S Bento4-1.6.0-639 -B Bento4-1.6.0-639/build \
    && cmake --build Bento4-1.6.0-639/build -j2 \
    && cp Bento4-1.6.0-639/build/mp4decrypt /usr/local/bin/ \
    && rm -rf Bento4-1.6.0-639 v1.6.0-639.zip
COPY sainibots.txt .
RUN pip install --no-cache-dir -r sainibots.txt && pip install --no-cache-dir --upgrade yt-dlp
COPY . .
CMD ["sh","-c","gunicorn --bind 0.0.0.0:${PORT:-8000} app:app & exec python main.py"]
