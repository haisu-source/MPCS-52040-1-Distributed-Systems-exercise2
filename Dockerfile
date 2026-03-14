FROM python:latest
RUN apt-get update -y
RUN pip install rpyc pyzmq
WORKDIR /code
