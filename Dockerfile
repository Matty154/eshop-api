# Używamy lekkiego obrazu Pythona
FROM python:3.11-slim

# Ustawiamy folder roboczy wewnątrz kontenera
WORKDIR /app

# Kopiujemy listę bibliotek i instalujemy je
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopiujemy resztę kodu
COPY . .

# Komenda startowa
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]