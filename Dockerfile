FROM python:3.12-alpine

MAINTAINER Mahdi

RUN mkdir /csv_reader
WORKDIR /csv_reader

RUN apk update && apk add --no-cache \
    gcc \
    musl-dev \
    python3-dev \
    linux-headers \
    libffi-dev \
    openssl-dev \
    postgresql-dev \
    build-base


ADD requirements.txt /csv_reader
RUN pip install -r requirements.txt


ADD . /csv_reader
