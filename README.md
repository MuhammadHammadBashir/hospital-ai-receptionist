<div align="center">

# 🏥 AI Receptionist — Voice-Powered Appointment System

### An intelligent voice agent that handles hospital appointment scheduling 24/7 — no human receptionist needed.

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.138+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![VAPI](https://img.shields.io/badge/VAPI-Voice%20AI-6C47FF?style=for-the-badge)](https://vapi.ai)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

</div>

---

## What Is This?

**AI Receptionist** is a production-ready voice agent system built for **Frontera Hospital**. Patients call a phone number, speak naturally, and the AI handles everything — booking appointments, cancellations, and schedule lookups — without any human involvement.

The voice layer is powered by **[VAPI](https://vapi.ai)**, which transcribes speech in real time and calls the REST API endpoints exposed by this backend. A **Streamlit admin dashboard** gives hospital staff a live view of all scheduled appointments.

```
Patient calls → VAPI Voice Agent → FastAPI Backend → SQLite Database
                                                  ↕
                                         Streamlit Dashboard (staff)
```

---

## Key Features

| Feature | Description |
|---|---|
| 📞 **24/7 Voice Booking** | Patients book appointments over a phone call at any hour |
| 🗓️ **Smart Scheduling** | Natural language date/time parsing handled by the voice layer |
| ❌ **Instant Cancellation** | Cancel by patient name + date, confirmed in real time |
| 📋 **Daily Schedule View** | Staff can pull up any day's active appointments instantly |
| 🖥️ **Admin Dashboard** | Streamlit portal for full manual control alongside the voice agent |
| ⚡ **Auto-Docs** | FastAPI generates interactive Swagger UI at `/docs` automatically |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        VAPI Platform                        │
│   Voice AI Agent (STT → LLM → TTS) + Function Calling      │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP POST (tool calls)
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              FastAPI Backend  (port 4444)                    │
│                                                             │
│  POST /schedule_appointment/                                │
│  POST /cancel_appointment/                                  │
│  POST /list_appointments/                                   │
└────────────────────────┬────────────────────────────────────┘
                         │ SQLAlchemy ORM
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              SQLite Database  (appointments_db.db)           │
└─────────────────────────────────────────────────────────────┘
                         ▲
                         │ HTTP requests
┌─────────────────────────────────────────────────────────────┐
│          Streamlit Admin Dashboard  (port 8501)              │
│          Hospital staff — schedule, cancel, view            │
└─────────────────────────────────────────────────────────────┘
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Voice AI** | VAPI (STT, LLM function-calling, TTS) |
| **Backend API** | FastAPI + Uvicorn |
| **Data Validation** | Pydantic v2 |
| **Database** | SQLite via SQLAlchemy ORM |
| **Admin Dashboard** | Streamlit |
| **Language** | Python 3.12+ |
| **Package Manager** | `uv` (also compatible with `pip`) |

---

## Project Structure

```text
ai-receptionist/
│
├── receptionist/               # Core application package
│   ├── __init__.py
│   ├── api.py                  # FastAPI endpoints & Pydantic schemas
│   └── database.py             # SQLAlchemy models & DB connection
│
├── dashboard/                  # Admin portal
│   └── app.py                  # Streamlit web dashboard
│
├── scripts/                    # Developer utilities
│   └── db_query.py             # Raw SQL query helper
│
├── appointments_db.db          # SQLite database (auto-generated on first run)
├── pyproject.toml              # Project metadata & dependencies
├── uv.lock                     # Locked dependency versions
└── README.md
```

---

## Getting Started

### Prerequisites

- Python **3.12+**
- A [VAPI](https://vapi.ai) account (for the voice layer)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-receptionist.git
cd ai-receptionist
```

### 2. Install Dependencies

Using `uv` (recommended — fast and deterministic):
```bash
uv sync
```

Or using standard `pip`:
```bash
pip install fastapi uvicorn sqlalchemy streamlit requests
```

### 3. Start the API Backend

```bash
uvicorn receptionist.api:app --host 127.0.0.1 --port 4444 --reload
```

The API is now live at **`http://127.0.0.1:4444`**.  
Interactive docs: **`http://127.0.0.1:4444/docs`**

### 4. Start the Admin Dashboard

In a second terminal:
```bash
streamlit run dashboard/app.py
```

Open **`http://localhost:8501`** in your browser to access the management portal.

---

## API Reference

### `POST /schedule_appointment/`

Book a new appointment.

```json
{
  "patient_name": "John Smith",
  "reason": "Annual checkup",
  "start_time": "2025-08-15T10:00:00"
}
```

### `POST /cancel_appointment/`

Cancel all active appointments for a patient on a given date.

```json
{
  "patient_name": "John Smith",
  "date": "2025-08-15"
}
```

### `POST /list_appointments/`

Retrieve all active (non-canceled) appointments for a date.

```json
{
  "date": "2025-08-15"
}
```

Full auto-generated documentation is available at `/docs` (Swagger UI) and `/redoc` (ReDoc) when the server is running.

---

## VAPI Integration

The backend exposes standard REST endpoints that VAPI calls as **tool functions** during a conversation. In your VAPI assistant configuration, register each endpoint as a tool:

| VAPI Tool Name | Endpoint |
|---|---|
| `schedule_appointment` | `POST /schedule_appointment/` |
| `cancel_appointment` | `POST /cancel_appointment/` |
| `list_appointments` | `POST /list_appointments/` |

Point the **Server URL** in VAPI to your publicly accessible backend (e.g., via `ngrok` for local dev or your deployed server URL for production).

---

## Database

The SQLite database is created automatically on first startup. The `appointments` table schema:

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Primary key |
| `patient_name` | TEXT | Full name of the patient |
| `reason` | TEXT | Reason for the visit (optional) |
| `start_time` | DATETIME | Appointment date and time |
| `canceled` | BOOLEAN | Soft-delete flag |
| `created_at` | DATETIME | Record creation timestamp |

To inspect the database directly, use the included utility:

```bash
python scripts/db_query.py
```

---

## License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">

Built with ❤️ · Powered by [VAPI](https://vapi.ai) · [FastAPI](https://fastapi.tiangolo.com) · [Streamlit](https://streamlit.io)

</div>
