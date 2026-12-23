FROM mcr.microsoft.com/playwright/python:v1.66.1-jammy
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
