# Python 3.12 on Debian Bookworm.  The official tag is multi-platform
# (linux/amd64 and linux/arm64); rebuilding with --pull picks up the latest
# Python 3.12 patch release and Debian security metadata.
FROM python:3.12-slim-bookworm AS build

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

ARG TARGETARCH
ARG VERSION=v1.5.0
ENV VERSION=${VERSION}

WORKDIR /app

# Chromium is used by the State Grid browser client.  Debian Bookworm ships
# chromium/chromium-driver for both amd64 and arm64; keep the install in one
# layer and remove apt metadata so it is not retained in the image.
RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        chromium \
        chromium-driver \
        tzdata; \
    rm -rf /var/lib/apt/lists/*

COPY ./requirements.txt /tmp/requirements.txt

RUN set -eux; \
    python -m pip install --upgrade pip; \
    python -m pip install --no-cache-dir -r /tmp/requirements.txt; \
    rm -f /tmp/requirements.txt

ENV LANG=C.UTF-8 TZ=Asia/Shanghai SETUPTOOLS_USE_DISTUTILS=local

CMD ["python3", "main.py"]
