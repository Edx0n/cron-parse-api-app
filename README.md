# Cron Parse API

![badge0](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white)
![badge1](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)

## Overview
Cron Parse API provides a robust way to manage and validate cron expressions. It allows users to store expressions, get human-readable descriptions, and compute future execution times.

## Features
- Create, Read, Update, Delete cron records.
- Validate cron syntax.
- Predict next 10 execution times.

## Tech Stack
- Python 3.11
- FastAPI
- Croniter

## Getting Started
1. Install dependencies: `pip install -r requirements.txt`
2. Run: `uvicorn app.main:app --reload`

## API Reference
| Method | Path | Description |
| --- | --- | --- |
| GET | /api/v1/cron | List all records |
| POST | /api/v1/cron | Create new record |
| GET | /api/v1/cron/{id}/preview | Get next execution times |
| DELETE | /api/v1/cron/{id} | Delete record |

## Project Structure
- app/
  - routers/
  - services/
  - main.py
  - store.py

## License
MIT

## Author
Built by [@Edx0n](https://github.com/Edx0n)