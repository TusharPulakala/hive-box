FROM python:3.14-alpine

WORKDIR /app

COPY test_api_server.py requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

CMD [ "pytest", "./test_api_server.py" ]