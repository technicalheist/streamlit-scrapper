# streamlit-scrapper

A Streamlit web application that scrapes pricing/calendar data from public APIs and exports the results as a downloadable CSV file.

## Features

- Paste a URL with query parameters to extract a property/resort ID
- Fetches availability and pricing calendar data via API
- Exports results as a CSV file directly from the browser
- Dockerized for easy deployment

## Requirements

- Python 3.8+ or Docker

## Setup (Local)

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the app:
   ```bash
   streamlit run app.py
   ```

## Setup (Docker)

```bash
docker-compose up -d
```

## Usage

1. Open the app in your browser (`http://localhost:8501`)
2. Paste a URL containing a `resort` query parameter
3. Click to generate and download the CSV

## Project Structure

```
streamlit-scrapper/
├── app.py              # Streamlit UI
├── helper.py           # API request and CSV logic
├── files/              # Output CSV files (auto-generated)
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## License

MIT
