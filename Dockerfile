FROM mcr.microsoft.com/playwright/python:v1.65.1-noble
WORKDIR /app
COPY requirements.txt .
RUN pip3 install -r requirements.txt
COPY . .
CMD ["pytest", "-m", "api"]