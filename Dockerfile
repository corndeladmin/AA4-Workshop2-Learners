FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY scripts/ scripts/
COPY ["Spreadsheet Dataset.xlsx", "./"]
COPY metadata.yml .

# Load the workshop spreadsheet into SQLite at image build time
RUN python scripts/build_db.py

EXPOSE 8001

CMD ["datasette", "serve", "--host", "0.0.0.0", "--port", "8001", \
     "--metadata", "metadata.yml", "--setting", "default_page_size", "50", \
     "--setting", "sql_time_limit_ms", "5000", "--setting", "facet_time_limit_ms", "1000", \
     "--immutable", "workshop.db"]
