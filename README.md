# Climate Monitoring API

## Project Overview

This project was using Python and FastAPI. The API receives, validates, stores and retrieves climate measurements from ClimateRelay. It supports outside temperature (°C), inside temperature (°C), inside humidity (%) and inside pressure (hPa). A simple dashboard displays the latest measurements.

## Technologies

Python 3.14, FastAPI, Uvicorn, Pydantic, unittest, pytest, HTML, JavaScript and Bootstrap.

## Project Structure

```text
ClimateMonitoring/
├── backend/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   ├── endpoints/
│   └── main.py
├── frontend/
├── tests/
│   ├── api_tests/
│   └── unit_tests/
├── docs/
│   └── test_report.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

Create and activate a virtual environment on Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Start the application:

```powershell
uvicorn backend.main:app --reload --port 8000
```

- Dashboard: http://127.0.0.1:8000/

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/temperature/outside` | Add outside temperature |
| GET | `/api/temperature/outside/latest` | Get outside temperature |
| POST | `/api/temperature/inside` | Add inside temperature |
| GET | `/api/temperature/inside/latest` | Get inside temperature |
| POST | `/api/humidity/inside` | Add inside humidity |
| GET | `/api/humidity/inside/latest` | Get inside humidity |
| POST | `/api/pressure/inside` | Add inside pressure |
| GET | `/api/pressure/inside/latest` | Get inside pressure |

## ClimateRelay

ClimateRelay receives sensor measurements through MQTT
and forwards them to the API using HTTP POST requests.

Start the API before running ClimateRelay.

Open a separate PowerShell terminal for each measurement
type in the directory containing ClimateRelay.exe.

### Outside Temperature

```powershell
.\ClimateRelay.exe -type outside-temp -url "https://localhost:8000/api/temperature/outside"
```

### Inside Temperature

```powershell
.\ClimateRelay.exe -type inside-temp -url "https://localhost:8000/api/temperature/inside"
```

### Inside Humidity

```powershell
.\ClimateRelay.exe -type inside-humidity -url "http://localhost:8000/api/humidity/inside"
```
### Inside Pressure

```powershell
.\ClimateRelay.exe -type inside-pressure -url "http://localhost:8000/api/pressure/inside"
```
ClimateRelay is only required for receiving live sensor measurements. Measurements can also be submitted manually using Postman.


## Architecture and Technical Choices

The project uses a layered architecture:

- **Models:** Define and validate measurement data using Pydantic.
- **Endpoints:** Handle HTTP requests and responses.
- **Services:** Handle business logic and measurement validation.
- **Repositories:** Store and retrieve measurements using an in-memory dictionary.

The design applies Separation of Concerns, Single Responsibility Principle, Dependency Injection.

## Testing

The project contains 37 automated tests using unittest, pytest and FastAPI TestClient.

```powershell
python -m pytest -v
```

| Measurement | API tests | Unit tests | Total |
|---|---:|---:|---:|
| Outside temperature | 6 | 4 | 10 |
| Inside temperature | 4 | 4 | 8 |
| Inside humidity | 4 | 6 | 10 |
| Inside pressure | 4 | 5 | 9 |
| **Total** | **18** | **19** | **37** |

All 37 tests passed successfully. See the [Test Report](docs/test_report.md) for detailed test cases, results and limitations.

## Known Limitations

- Measurements are lost when the application restarts.
- Only the latest measurement for each measurement area is stored.

## AI Usage

ChatGPT was used as support for learning Python and FastAPI, discussing architecture, debugging, writing tests and improving documentation.


