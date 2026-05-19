FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y iputils-ping && rm -rf /var/lib/apt7lists*

COPY escaner_red.py .

ENTRYPOINT ["python", "escaner_red.py"]