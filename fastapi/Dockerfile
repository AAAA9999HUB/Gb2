FROM python:3.12-slim

COPY fastapi/ fastapi/

WORKDIR /

RUN pip install fastapi[standard]

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]
